"""
SimpleLang Compiler
Main compiler driver that orchestrates all compilation phases
"""

import sys
import os
from colorama import Fore, Style, init

from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.semantic.semantic_analyzer import SemanticAnalyzer
from src.codegen.ir_generator import IRGenerator
from src.optimizer.optimizer import Optimizer
from src.codegen.code_generator import CodeGenerator
from src.utils.ast_visualizer import ASTVisualizer

# Initialize colorama for cross-platform colored output
init(autoreset=True)


class Compiler:
    """Main compiler class"""

    def __init__(self, verbose=False, optimize=True):
        self.verbose = verbose
        self.optimize = optimize
        self.lexer = Lexer()
        self.parser = Parser()
        self.semantic_analyzer = SemanticAnalyzer()
        self.ir_generator = IRGenerator()
        self.optimizer = Optimizer()
        self.code_generator = CodeGenerator()
        self.ast_visualizer = ASTVisualizer()

    def compile(self, source_code, source_file=None):
        """Compile source code through all phases"""
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}SimpleLang Compiler")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

        # Phase 1: Lexical Analysis
        print(f"{Fore.YELLOW}Phase 1: Lexical Analysis (Tokenization){Style.RESET_ALL}")
        self.lexer.build()
        tokens = self.lexer.tokenize(source_code)

        if self.lexer.errors:
            print(f"{Fore.RED}Lexical errors found:{Style.RESET_ALL}")
            for error in self.lexer.errors:
                print(f"  {Fore.RED}✗ {error}{Style.RESET_ALL}")
            return None

        print(f"{Fore.GREEN}✓ Lexical analysis successful ({len(tokens)} tokens){Style.RESET_ALL}\n")

        if self.verbose:
            print("Tokens:")
            for token in tokens[:20]:  # Show first 20 tokens
                print(f"  {token}")
            if len(tokens) > 20:
                print(f"  ... and {len(tokens) - 20} more")
            print()

        # Phase 2: Syntax Analysis (Parsing)
        print(f"{Fore.YELLOW}Phase 2: Syntax Analysis (Parsing){Style.RESET_ALL}")
        self.parser.build()
        ast = self.parser.parse(source_code)

        if self.parser.errors or not ast:
            print(f"{Fore.RED}Syntax errors found:{Style.RESET_ALL}")
            for error in self.parser.errors:
                print(f"  {Fore.RED}✗ {error}{Style.RESET_ALL}")
            return None

        print(f"{Fore.GREEN}✓ Parsing successful (AST generated){Style.RESET_ALL}\n")

        if self.verbose:
            print(f"AST: {ast}")
            print(f"Statements: {len(ast.statements)}\n")

        # Phase 3: Semantic Analysis
        print(f"{Fore.YELLOW}Phase 3: Semantic Analysis (Type Checking){Style.RESET_ALL}")
        success = self.semantic_analyzer.analyze(ast)

        if self.semantic_analyzer.warnings:
            print(f"{Fore.YELLOW}Warnings:{Style.RESET_ALL}")
            for warning in self.semantic_analyzer.warnings:
                print(f"  {Fore.YELLOW}⚠ {warning}{Style.RESET_ALL}")

        if not success:
            print(f"{Fore.RED}Semantic errors found:{Style.RESET_ALL}")
            for error in self.semantic_analyzer.errors:
                print(f"  {Fore.RED}✗ {error}{Style.RESET_ALL}")
            return None

        print(f"{Fore.GREEN}✓ Semantic analysis successful{Style.RESET_ALL}\n")

        # Phase 4: Intermediate Code Generation
        print(f"{Fore.YELLOW}Phase 4: Intermediate Code Generation (Three-Address Code){Style.RESET_ALL}")
        ir_instructions = self.ir_generator.generate(ast)
        print(f"{Fore.GREEN}✓ IR generation successful ({len(ir_instructions)} instructions){Style.RESET_ALL}\n")

        if self.verbose:
            print("Intermediate Representation (first 20 instructions):")
            for i, instr in enumerate(ir_instructions[:20]):
                print(f"  {i:4d}: {instr}")
            if len(ir_instructions) > 20:
                print(f"  ... and {len(ir_instructions) - 20} more")
            print()

        # Phase 5: Optimization
        if self.optimize:
            print(f"{Fore.YELLOW}Phase 5: Optimization{Style.RESET_ALL}")
            optimized_ir = self.optimizer.optimize(ir_instructions)
            reduction = len(ir_instructions) - len(optimized_ir)
            if reduction > 0:
                percent = 100 * reduction / len(ir_instructions)
                print(f"{Fore.GREEN}✓ Optimization complete (removed {reduction} instructions, {percent:.1f}%){Style.RESET_ALL}\n")
            else:
                print(f"{Fore.GREEN}✓ Optimization complete (no optimizations applied){Style.RESET_ALL}\n")

            if self.verbose and reduction > 0:
                print(f"Optimized IR ({len(optimized_ir)} instructions):")
                for i, instr in enumerate(optimized_ir[:20]):
                    print(f"  {i:4d}: {instr}")
                if len(optimized_ir) > 20:
                    print(f"  ... and {len(optimized_ir) - 20} more")
                print()

            ir_instructions = optimized_ir
        else:
            print(f"{Fore.YELLOW}Phase 5: Optimization (skipped){Style.RESET_ALL}\n")

        # Phase 6: Code Generation
        print(f"{Fore.YELLOW}Phase 6: Code Generation (Python){Style.RESET_ALL}")
        target_code = self.code_generator.generate(ir_instructions)
        print(f"{Fore.GREEN}✓ Code generation successful{Style.RESET_ALL}\n")

        if self.verbose:
            print("Generated Code:")
            print("-" * 60)
            print(target_code)
            print("-" * 60)
            print()

        return {
            'tokens': tokens,
            'ast': ast,
            'ir': ir_instructions,
            'code': target_code
        }

    def compile_file(self, input_file, output_file=None, visualize_ast=False):
        """Compile a source file"""
        # Read source file
        try:
            with open(input_file, 'r') as f:
                source_code = f.read()
        except FileNotFoundError:
            print(f"{Fore.RED}Error: File '{input_file}' not found{Style.RESET_ALL}")
            return None
        except Exception as e:
            print(f"{Fore.RED}Error reading file: {e}{Style.RESET_ALL}")
            return None

        # Compile
        result = self.compile(source_code, input_file)

        if result is None:
            return None

        # Save output
        if output_file:
            try:
                with open(output_file, 'w') as f:
                    f.write(result['code'])
                print(f"{Fore.GREEN}✓ Output written to {output_file}{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.RED}Error writing output file: {e}{Style.RESET_ALL}")

        # Visualize AST if requested
        if visualize_ast and result['ast']:
            print(f"\n{Fore.YELLOW}Generating AST visualization...{Style.RESET_ALL}")
            base_name = os.path.splitext(input_file)[0]
            ast_file = f"{base_name}_ast"
            try:
                self.ast_visualizer.visualize(result['ast'], ast_file, format='png')
                print(f"{Fore.GREEN}✓ AST visualization saved{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.YELLOW}Warning: Could not generate AST visualization: {e}{Style.RESET_ALL}")

        return result

    def print_phase_output(self, phase, output):
        """Print output from a specific phase"""
        print(f"\n{Fore.CYAN}{phase} Output:{Style.RESET_ALL}")
        print("-" * 60)
        print(output)
        print("-" * 60)


def main():
    """Main entry point for command-line usage"""
    import argparse

    parser = argparse.ArgumentParser(description='SimpleLang Compiler')
    parser.add_argument('input_file', help='Input source file (.sl)')
    parser.add_argument('-o', '--output', help='Output file (default: <input>.py)')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('--no-optimize', action='store_true', help='Disable optimizations')
    parser.add_argument('--visualize-ast', action='store_true', help='Generate AST visualization')
    parser.add_argument('--run', action='store_true', help='Run the generated code')

    args = parser.parse_args()

    # Determine output file
    if args.output:
        output_file = args.output
    else:
        base_name = os.path.splitext(args.input_file)[0]
        output_file = f"{base_name}.py"

    # Create compiler
    compiler = Compiler(verbose=args.verbose, optimize=not args.no_optimize)

    # Compile
    result = compiler.compile_file(args.input_file, output_file, args.visualize_ast)

    if result is None:
        sys.exit(1)

    # Run if requested
    if args.run and result:
        print(f"\n{Fore.CYAN}Running generated code:{Style.RESET_ALL}")
        print("=" * 60)
        try:
            exec(result['code'])
        except Exception as e:
            print(f"{Fore.RED}Runtime error: {e}{Style.RESET_ALL}")
            sys.exit(1)

    print(f"\n{Fore.GREEN}Compilation successful!{Style.RESET_ALL}")


if __name__ == '__main__':
    main()

"""
Semantic Analyzer for SimpleLang
Performs type checking, scope resolution, and semantic validation
"""

from src.ast_nodes import *


class SymbolTable:
    """Symbol table for tracking variables and functions"""

    def __init__(self, parent=None):
        self.symbols = {}
        self.parent = parent

    def define(self, name, symbol_type, value_type=None):
        """Define a new symbol"""
        if name in self.symbols:
            return False
        self.symbols[name] = {
            'type': symbol_type,  # 'variable' or 'function'
            'value_type': value_type,  # int, float, string, bool
            'params': None,
            'return_type': None
        }
        return True

    def define_function(self, name, params, return_type):
        """Define a function"""
        if name in self.symbols:
            return False
        self.symbols[name] = {
            'type': 'function',
            'params': params,
            'return_type': return_type
        }
        return True

    def lookup(self, name):
        """Look up a symbol in this scope or parent scopes"""
        if name in self.symbols:
            return self.symbols[name]
        elif self.parent:
            return self.parent.lookup(name)
        return None

    def lookup_local(self, name):
        """Look up a symbol only in this scope"""
        return self.symbols.get(name)


class SemanticAnalyzer:
    """Semantic analyzer for SimpleLang"""

    def __init__(self):
        self.current_scope = SymbolTable()
        self.errors = []
        self.warnings = []
        self.in_loop = 0
        self.in_function = None
        self.current_function_return_type = None

    def error(self, message, lineno=0):
        """Record a semantic error"""
        self.errors.append(f"Line {lineno}: {message}")

    def warning(self, message, lineno=0):
        """Record a semantic warning"""
        self.warnings.append(f"Line {lineno}: {message}")

    def enter_scope(self):
        """Enter a new scope"""
        self.current_scope = SymbolTable(parent=self.current_scope)

    def exit_scope(self):
        """Exit current scope"""
        if self.current_scope.parent:
            self.current_scope = self.current_scope.parent

    def analyze(self, ast):
        """Analyze the AST"""
        self.errors = []
        self.warnings = []
        if isinstance(ast, Program):
            for stmt in ast.statements:
                self.visit(stmt)
        return len(self.errors) == 0

    def visit(self, node):
        """Visit a node in the AST"""
        method_name = f'visit_{node.__class__.__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        """Default visitor"""
        return None

    def visit_Program(self, node):
        """Visit program node"""
        for stmt in node.statements:
            self.visit(stmt)

    def visit_Declaration(self, node):
        """Visit declaration node"""
        # Check if variable already exists in current scope
        if self.current_scope.lookup_local(node.name):
            self.error(f"Variable '{node.name}' already declared in this scope", node.lineno)
            return None

        # Define the variable
        self.current_scope.define(node.name, 'variable', node.type_name)

        # Type check the initial value if present
        if node.value:
            value_type = self.visit(node.value)
            if value_type and not self.is_compatible(node.type_name, value_type):
                self.error(
                    f"Type mismatch: cannot assign {value_type} to {node.type_name}",
                    node.lineno
                )

        return node.type_name

    def visit_Assignment(self, node):
        """Visit assignment node"""
        # Check if variable exists
        symbol = self.current_scope.lookup(node.name)
        if not symbol:
            self.error(f"Undefined variable '{node.name}'", node.lineno)
            return None

        if symbol['type'] != 'variable':
            self.error(f"'{node.name}' is not a variable", node.lineno)
            return None

        # Type check the value
        value_type = self.visit(node.value)
        if value_type and not self.is_compatible(symbol['value_type'], value_type):
            self.error(
                f"Type mismatch: cannot assign {value_type} to {symbol['value_type']}",
                node.lineno
            )

        return symbol['value_type']

    def visit_BinaryOp(self, node):
        """Visit binary operation node"""
        left_type = self.visit(node.left)
        right_type = self.visit(node.right)

        if not left_type or not right_type:
            return None

        # Arithmetic operators
        if node.op in ['+', '-', '*', '/', '%']:
            if left_type in ['int', 'float'] and right_type in ['int', 'float']:
                # Result is float if either operand is float
                if left_type == 'float' or right_type == 'float':
                    return 'float'
                return 'int'
            elif node.op == '+' and left_type == 'string' and right_type == 'string':
                return 'string'
            else:
                self.error(
                    f"Invalid operands for '{node.op}': {left_type} and {right_type}",
                    node.lineno
                )
                return None

        # Comparison operators
        elif node.op in ['<', '>', '<=', '>=']:
            if left_type in ['int', 'float'] and right_type in ['int', 'float']:
                return 'bool'
            else:
                self.error(
                    f"Invalid operands for '{node.op}': {left_type} and {right_type}",
                    node.lineno
                )
                return None

        # Equality operators
        elif node.op in ['==', '!=']:
            if self.is_compatible(left_type, right_type):
                return 'bool'
            else:
                self.warning(
                    f"Comparing incompatible types: {left_type} and {right_type}",
                    node.lineno
                )
                return 'bool'

        # Logical operators
        elif node.op in ['and', 'or']:
            if left_type == 'bool' and right_type == 'bool':
                return 'bool'
            else:
                self.error(
                    f"Logical operators require boolean operands, got {left_type} and {right_type}",
                    node.lineno
                )
                return None

        return None

    def visit_UnaryOp(self, node):
        """Visit unary operation node"""
        expr_type = self.visit(node.expr)

        if not expr_type:
            return None

        if node.op == 'not':
            if expr_type == 'bool':
                return 'bool'
            else:
                self.error(f"'not' operator requires boolean operand, got {expr_type}", node.lineno)
                return None

        elif node.op in ['+', '-']:
            if expr_type in ['int', 'float']:
                return expr_type
            else:
                self.error(f"Unary '{node.op}' requires numeric operand, got {expr_type}", node.lineno)
                return None

        return None

    def visit_Literal(self, node):
        """Visit literal node"""
        return node.type_name

    def visit_Identifier(self, node):
        """Visit identifier node"""
        symbol = self.current_scope.lookup(node.name)
        if not symbol:
            self.error(f"Undefined variable '{node.name}'", node.lineno)
            return None

        if symbol['type'] != 'variable':
            self.error(f"'{node.name}' is not a variable", node.lineno)
            return None

        return symbol['value_type']

    def visit_IfStatement(self, node):
        """Visit if statement node"""
        cond_type = self.visit(node.condition)
        if cond_type and cond_type != 'bool':
            self.error(f"If condition must be boolean, got {cond_type}", node.lineno)

        self.enter_scope()
        self.visit(node.then_stmt)
        self.exit_scope()

        if node.else_stmt:
            self.enter_scope()
            self.visit(node.else_stmt)
            self.exit_scope()

    def visit_WhileStatement(self, node):
        """Visit while statement node"""
        cond_type = self.visit(node.condition)
        if cond_type and cond_type != 'bool':
            self.error(f"While condition must be boolean, got {cond_type}", node.lineno)

        self.in_loop += 1
        self.enter_scope()
        self.visit(node.body)
        self.exit_scope()
        self.in_loop -= 1

    def visit_ForStatement(self, node):
        """Visit for statement node"""
        self.enter_scope()
        self.visit(node.init)

        cond_type = self.visit(node.condition)
        if cond_type and cond_type != 'bool':
            self.error(f"For condition must be boolean, got {cond_type}", node.lineno)

        self.visit(node.update)

        self.in_loop += 1
        self.visit(node.body)
        self.in_loop -= 1

        self.exit_scope()

    def visit_FunctionDecl(self, node):
        """Visit function declaration node"""
        # Check if function already exists
        if self.current_scope.lookup_local(node.name):
            self.error(f"Function '{node.name}' already declared", node.lineno)
            return

        # Define the function
        self.current_scope.define_function(node.name, node.params, node.return_type)

        # Enter function scope
        old_function = self.in_function
        old_return_type = self.current_function_return_type
        self.in_function = node.name
        self.current_function_return_type = node.return_type

        self.enter_scope()

        # Add parameters to function scope
        for param_type, param_name in node.params:
            if not self.current_scope.define(param_name, 'variable', param_type):
                self.error(f"Duplicate parameter '{param_name}'", node.lineno)

        # Visit function body
        self.visit(node.body)

        self.exit_scope()
        self.in_function = old_function
        self.current_function_return_type = old_return_type

    def visit_FunctionCall(self, node):
        """Visit function call node"""
        symbol = self.current_scope.lookup(node.name)
        if not symbol:
            self.error(f"Undefined function '{node.name}'", node.lineno)
            return None

        if symbol['type'] != 'function':
            self.error(f"'{node.name}' is not a function", node.lineno)
            return None

        # Check argument count
        if len(node.args) != len(symbol['params']):
            self.error(
                f"Function '{node.name}' expects {len(symbol['params'])} arguments, got {len(node.args)}",
                node.lineno
            )
            return symbol['return_type']

        # Check argument types
        for i, (arg, (param_type, _)) in enumerate(zip(node.args, symbol['params'])):
            arg_type = self.visit(arg)
            if arg_type and not self.is_compatible(param_type, arg_type):
                self.error(
                    f"Argument {i + 1} type mismatch: expected {param_type}, got {arg_type}",
                    node.lineno
                )

        return symbol['return_type']

    def visit_ReturnStatement(self, node):
        """Visit return statement node"""
        if not self.in_function:
            self.error("Return statement outside function", node.lineno)
            return

        if node.expr:
            expr_type = self.visit(node.expr)
            if expr_type and not self.is_compatible(self.current_function_return_type, expr_type):
                self.error(
                    f"Return type mismatch: expected {self.current_function_return_type}, got {expr_type}",
                    node.lineno
                )
        else:
            if self.current_function_return_type:
                self.error(
                    f"Function must return {self.current_function_return_type}",
                    node.lineno
                )

    def visit_PrintStatement(self, node):
        """Visit print statement node"""
        for arg in node.args:
            self.visit(arg)

    def visit_Block(self, node):
        """Visit block node"""
        for stmt in node.statements:
            self.visit(stmt)

    def visit_BreakStatement(self, node):
        """Visit break statement node"""
        if self.in_loop == 0:
            self.error("Break statement outside loop", node.lineno)

    def visit_ContinueStatement(self, node):
        """Visit continue statement node"""
        if self.in_loop == 0:
            self.error("Continue statement outside loop", node.lineno)

    def visit_ExpressionStatement(self, node):
        """Visit expression statement node"""
        self.visit(node.expr)

    def is_compatible(self, target_type, source_type):
        """Check if source type can be assigned to target type"""
        if target_type == source_type:
            return True
        # Allow int to float conversion
        if target_type == 'float' and source_type == 'int':
            return True
        return False

    def print_errors(self):
        """Print all errors"""
        for error in self.errors:
            print(f"Error: {error}")

    def print_warnings(self):
        """Print all warnings"""
        for warning in self.warnings:
            print(f"Warning: {warning}")

# SimpleLang Compiler

A complete, educational compiler implementation for a simple programming language, built from scratch in Python. This project demonstrates all major phases of compilation: lexical analysis, syntax analysis, semantic analysis, intermediate code generation, optimization, and code generation.

## Features

- **Lexical Analysis (Tokenizer)** - Converts source code into tokens using PLY (Python Lex-Yacc)
- **Syntax Analysis (Parser)** - Builds Abstract Syntax Tree (AST) using LALR parsing
- **Semantic Analysis** - Type checking, scope resolution, and semantic validation
- **Intermediate Code Generation** - Generates Three-Address Code (TAC) representation
- **Optimization Passes** - Constant folding, constant propagation, and dead code elimination
- **Code Generation** - Generates executable Python code
- **AST Visualization** - Creates visual representations of the AST using Graphviz
- **Comprehensive Test Suite** - Unit tests for each compiler phase
- **Detailed Documentation** - Compiler theory and design decision documentation

## Language Features

SimpleLang supports:
- **Data Types**: `int`, `float`, `string`, `bool`
- **Variables**: Declaration and assignment
- **Operators**: Arithmetic (`+`, `-`, `*`, `/`, `%`), comparison (`<`, `>`, `<=`, `>=`, `==`, `!=`), logical (`and`, `or`, `not`)
- **Control Flow**: `if`/`else`, `while`, `for`
- **Functions**: Declaration, calls, and recursion
- **Built-in Functions**: `print()`
- **Comments**: Line comments starting with `#`

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd Compiler-Design---Mini-Programming-Language
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

For AST visualization, you also need Graphviz:
- **Ubuntu/Debian**: `sudo apt-get install graphviz`
- **macOS**: `brew install graphviz`
- **Windows**: Download from https://graphviz.org/download/

## Quick Start

### Hello World

Create a file `hello.sl`:
```simplelang
string message = "Hello, World!";
print(message);
```

Compile and run:
```bash
python -m src.compiler hello.sl --run
```

### Factorial Example

Create a file `factorial.sl`:
```simplelang
function factorial(int n) : int {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    }
}

int result = factorial(5);
print(result);
```

Compile with verbose output and AST visualization:
```bash
python -m src.compiler factorial.sl -v --visualize-ast --run
```

## Usage

### Command Line Interface

```bash
python -m src.compiler [options] <input_file>
```

**Options:**
- `-o, --output <file>` - Specify output file (default: `<input>.py`)
- `-v, --verbose` - Enable verbose output showing all compilation phases
- `--no-optimize` - Disable optimization passes
- `--visualize-ast` - Generate AST visualization (requires Graphviz)
- `--run` - Execute the generated code immediately

### Examples

**Basic compilation:**
```bash
python -m src.compiler examples/01_hello_world.sl
```

**Compile with optimization and run:**
```bash
python -m src.compiler examples/06_fibonacci.sl --run
```

**Verbose compilation with AST visualization:**
```bash
python -m src.compiler examples/08_complex.sl -v --visualize-ast
```

**Compile without optimization:**
```bash
python -m src.compiler examples/10_optimization_test.sl --no-optimize
```

## Language Syntax

### Variable Declaration and Assignment
```simplelang
int x = 10;
float pi = 3.14;
string name = "SimpleLang";
bool flag = true;

x = 20;  # Assignment
```

### Arithmetic Operations
```simplelang
int a = 10 + 5;
int b = 20 - 3;
int c = 4 * 7;
int d = 15 / 3;
int e = 17 % 5;
```

### Conditionals
```simplelang
int age = 18;

if (age >= 18) {
    print("Adult");
} else {
    print("Minor");
}
```

### Loops

**While loop:**
```simplelang
int i = 0;
while (i < 5) {
    print(i);
    i = i + 1;
}
```

**For loop:**
```simplelang
int sum = 0;
for (int i = 1; i <= 10; i = i + 1;) {
    sum = sum + i;
}
print(sum);
```

### Functions
```simplelang
function add(int a, int b) : int {
    return a + b;
}

function greet(string name) : string {
    return "Hello, " + name;
}

int result = add(5, 3);
print(result);
```

### Boolean Operations
```simplelang
bool a = true;
bool b = false;

bool andResult = a and b;
bool orResult = a or b;
bool notResult = not a;
```

## Project Structure

```
Compiler-Design---Mini-Programming-Language/
├── src/
│   ├── lexer/              # Lexical analyzer
│   │   ├── __init__.py
│   │   └── lexer.py
│   ├── parser/             # Syntax analyzer
│   │   ├── __init__.py
│   │   └── parser.py
│   ├── semantic/           # Semantic analyzer
│   │   ├── __init__.py
│   │   └── semantic_analyzer.py
│   ├── codegen/            # Code generation
│   │   ├── __init__.py
│   │   ├── ir_generator.py
│   │   └── code_generator.py
│   ├── optimizer/          # Optimization passes
│   │   ├── __init__.py
│   │   └── optimizer.py
│   ├── utils/              # Utilities
│   │   ├── __init__.py
│   │   └── ast_visualizer.py
│   ├── ast_nodes.py        # AST node definitions
│   └── compiler.py         # Main compiler driver
├── tests/                  # Unit tests
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_semantic.py
│   └── test_optimizer.py
├── examples/               # Example programs
│   ├── 01_hello_world.sl
│   ├── 02_arithmetic.sl
│   ├── 03_conditionals.sl
│   ├── 04_loops.sl
│   ├── 05_functions.sl
│   ├── 06_fibonacci.sl
│   ├── 07_factorial.sl
│   ├── 08_complex.sl
│   ├── 09_type_checking.sl
│   └── 10_optimization_test.sl
├── docs/                   # Documentation
│   └── COMPILER_THEORY.md
├── GRAMMAR.md              # Language grammar specification
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Compilation Phases

### 1. Lexical Analysis
Converts source code into tokens (keywords, identifiers, literals, operators).

**Example:**
```
Input: int x = 42;
Output: [INT_TYPE, ID(x), ASSIGN, INTEGER(42), SEMICOLON]
```

### 2. Syntax Analysis
Parses tokens according to grammar rules and builds an Abstract Syntax Tree (AST).

**Example:**
```
Input: int x = 5 + 3;
AST:
  Declaration
    ├─ type: int
    ├─ name: x
    └─ value: BinaryOp(+)
              ├─ left: Literal(5)
              └─ right: Literal(3)
```

### 3. Semantic Analysis
Performs type checking, scope resolution, and semantic validation.

**Checks:**
- Variable declarations before use
- Type compatibility
- Function signatures
- Control flow validity (break/continue in loops)

### 4. Intermediate Code Generation
Generates Three-Address Code (TAC), a simple intermediate representation.

**Example:**
```
Source: int z = (x + y) * 2;

TAC:
  t0 = x + y
  t1 = t0 * 2
  z = t1
```

### 5. Optimization
Applies various optimization passes to improve the generated code.

**Optimizations:**
- **Constant Folding**: Evaluate constant expressions at compile time
- **Constant Propagation**: Replace variables with their constant values
- **Dead Code Elimination**: Remove unused code

**Example:**
```
Before:
  t0 = 5 + 3
  x = t0

After:
  x = 8
```

### 6. Code Generation
Generates executable Python code from the optimized intermediate representation.

## Running Tests

Run all unit tests:
```bash
python -m pytest tests/
```

Run specific test files:
```bash
python tests/test_lexer.py
python tests/test_parser.py
python tests/test_semantic.py
python tests/test_optimizer.py
```

## Examples

The `examples/` directory contains comprehensive test programs:

1. **01_hello_world.sl** - Basic hello world program
2. **02_arithmetic.sl** - Arithmetic operations
3. **03_conditionals.sl** - If/else statements
4. **04_loops.sl** - While and for loops
5. **05_functions.sl** - Function definitions and calls
6. **06_fibonacci.sl** - Recursive Fibonacci
7. **07_factorial.sl** - Factorial (recursive and iterative)
8. **08_complex.sl** - Complex program with multiple features
9. **09_type_checking.sl** - Type system examples
10. **10_optimization_test.sl** - Optimization demonstration

Run all examples:
```bash
for file in examples/*.sl; do
    echo "Compiling $file..."
    python -m src.compiler "$file" --run
done
```

## Documentation

- **[GRAMMAR.md](GRAMMAR.md)** - Complete language grammar specification
- **[docs/COMPILER_THEORY.md](docs/COMPILER_THEORY.md)** - Detailed compiler theory and design decisions

## Technical Details

### Technologies Used
- **Python 3.7+** - Implementation language
- **PLY (Python Lex-Yacc)** - Lexer and parser generator
- **Graphviz** - AST visualization
- **pytest** - Testing framework
- **colorama** - Colored terminal output

### Compiler Design Patterns
- **Visitor Pattern** - For AST traversal
- **Symbol Table** - For scope and type management
- **Three-Address Code** - For intermediate representation
- **Multi-pass Optimization** - For code improvement

### Type System
- Static typing with explicit type declarations
- Limited type coercion (int → float only)
- Strong type checking at compile time

## Limitations and Future Work

### Current Limitations
- No arrays or complex data structures
- No pointer or reference types
- Limited standard library (only print)
- No module/import system
- Single-file programs only

### Potential Enhancements
- Arrays and lists
- Structures/records
- Classes and objects
- Exception handling
- Standard library expansion
- Multiple file support
- Better error messages with code context
- Additional optimization passes
- Alternative backends (LLVM, WebAssembly, etc.)

## Contributing

This is an educational project. Contributions are welcome! Some areas for improvement:
- Additional optimization passes
- Better error messages
- More language features
- Performance improvements
- Documentation improvements

## Educational Value

This compiler is designed for educational purposes to demonstrate:
- Compiler construction principles
- Language design decisions
- Optimization techniques
- Software engineering best practices

It's ideal for:
- Computer science students learning compiler design
- Developers interested in language implementation
- Understanding how programming languages work
- Experimenting with compiler optimizations

## References

- **Compilers: Principles, Techniques, and Tools** (Dragon Book) - Aho, Sethi, Ullman
- **Modern Compiler Implementation** - Andrew Appel
- **Engineering a Compiler** - Cooper & Torczon
- **Crafting Interpreters** - Robert Nystrom
- **PLY Documentation** - David Beazley

## License

This project is created for educational purposes.

## Author

Created as a comprehensive demonstration of compiler construction principles.

## Acknowledgments

- PLY (Python Lex-Yacc) for providing excellent tools for lexing and parsing
- The compiler design community for comprehensive documentation and examples
- All the classic compiler textbooks that inspired this implementation

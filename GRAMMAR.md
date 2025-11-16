# SimpleLang Grammar Specification

## Overview
SimpleLang is a statically-typed, imperative programming language designed for educational purposes to demonstrate compiler construction principles.

## Lexical Elements

### Keywords
```
int, float, string, bool, true, false
if, else, while, for, break, continue
function, return
print
```

### Operators
```
Arithmetic: +, -, *, /, %
Comparison: ==, !=, <, >, <=, >=
Logical: and, or, not
Assignment: =
```

### Delimiters
```
( ) { } [ ] , ; :
```

### Literals
```
INTEGER: [0-9]+
FLOAT: [0-9]+\.[0-9]+
STRING: "[^"]*"
BOOLEAN: true | false
```

### Identifiers
```
ID: [a-zA-Z_][a-zA-Z0-9_]*
```

## Grammar (BNF-like notation)

```bnf
program ::= statement_list

statement_list ::= statement*

statement ::= declaration_statement
            | assignment_statement
            | if_statement
            | while_statement
            | for_statement
            | function_declaration
            | return_statement
            | print_statement
            | expression_statement
            | block_statement
            | break_statement
            | continue_statement

declaration_statement ::= type ID (= expression)? ;

assignment_statement ::= ID = expression ;

if_statement ::= if ( expression ) statement (else statement)?

while_statement ::= while ( expression ) statement

for_statement ::= for ( declaration_statement expression ; assignment_statement ) statement

function_declaration ::= function ID ( parameter_list? ) : type block_statement

parameter_list ::= parameter (, parameter)*

parameter ::= type ID

return_statement ::= return expression? ;

print_statement ::= print ( expression_list? ) ;

expression_statement ::= expression ;

block_statement ::= { statement_list }

break_statement ::= break ;

continue_statement ::= continue ;

expression_list ::= expression (, expression)*

expression ::= logical_or

logical_or ::= logical_and (or logical_and)*

logical_and ::= equality (and equality)*

equality ::= comparison ((== | !=) comparison)*

comparison ::= term ((< | > | <= | >=) term)*

term ::= factor ((+ | -) factor)*

factor ::= unary ((* | / | %) unary)*

unary ::= (not | - | +)? primary

primary ::= INTEGER
          | FLOAT
          | STRING
          | BOOLEAN
          | ID
          | function_call
          | ( expression )

function_call ::= ID ( expression_list? )

type ::= int | float | string | bool
```

## Operator Precedence (Highest to Lowest)
1. Primary expressions (literals, identifiers, parentheses)
2. Unary operators (-, +, not)
3. Multiplicative (*, /, %)
4. Additive (+, -)
5. Comparison (<, >, <=, >=)
6. Equality (==, !=)
7. Logical AND (and)
8. Logical OR (or)
9. Assignment (=)

## Type System
- **int**: 32-bit signed integer
- **float**: 64-bit floating point
- **string**: UTF-8 string
- **bool**: Boolean (true/false)

## Semantic Rules
1. Variables must be declared before use
2. Type checking is static and strict (no implicit conversions except int to float)
3. Functions must return a value matching their declared type (or void)
4. Break and continue can only appear inside loops
5. All code paths in non-void functions must return a value

## Example Programs

### Example 1: Basic arithmetic
```simplelang
int x = 10;
int y = 20;
int sum = x + y;
print(sum);
```

### Example 2: Control flow
```simplelang
int n = 10;
int i = 0;
int factorial = 1;

while (i < n) {
    i = i + 1;
    factorial = factorial * i;
}
print(factorial);
```

### Example 3: Functions
```simplelang
function add(int a, int b) : int {
    return a + b;
}

function main() : int {
    int result = add(5, 3);
    print(result);
    return 0;
}
```

### Example 4: Conditionals
```simplelang
int age = 18;

if (age >= 18) {
    print("Adult");
} else {
    print("Minor");
}
```

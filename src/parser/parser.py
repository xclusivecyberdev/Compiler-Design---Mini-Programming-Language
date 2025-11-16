"""
Syntax Analyzer (Parser) for SimpleLang
Uses PLY (Python Lex-Yacc) for parsing
Builds an Abstract Syntax Tree (AST)
"""

import ply.yacc as yacc
from src.lexer.lexer import Lexer
from src.ast_nodes import *


class Parser:
    """Parser for SimpleLang"""

    def __init__(self):
        self.lexer = Lexer()
        self.lexer.build()
        self.tokens = self.lexer.tokens
        self.parser = None
        self.errors = []

    # Operator precedence and associativity
    precedence = (
        ('left', 'OR'),
        ('left', 'AND'),
        ('left', 'EQ', 'NE'),
        ('left', 'LT', 'GT', 'LE', 'GE'),
        ('left', 'PLUS', 'MINUS'),
        ('left', 'TIMES', 'DIVIDE', 'MODULO'),
        ('right', 'NOT', 'UMINUS', 'UPLUS'),
    )

    # Grammar rules

    def p_program(self, p):
        """program : statement_list"""
        p[0] = Program(p[1])

    def p_statement_list(self, p):
        """statement_list : statement_list statement
                          | statement"""
        if len(p) == 3:
            p[0] = p[1] + [p[2]]
        else:
            p[0] = [p[1]]

    def p_statement(self, p):
        """statement : declaration_statement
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
                     | continue_statement"""
        p[0] = p[1]

    def p_declaration_statement(self, p):
        """declaration_statement : type ID ASSIGN expression SEMICOLON
                                 | type ID SEMICOLON"""
        if len(p) == 6:
            p[0] = Declaration(p[1], p[2], p[4], lineno=p.lineno(1))
        else:
            p[0] = Declaration(p[1], p[2], None, lineno=p.lineno(1))

    def p_assignment_statement(self, p):
        """assignment_statement : ID ASSIGN expression SEMICOLON"""
        p[0] = Assignment(p[1], p[3], lineno=p.lineno(1))

    def p_if_statement(self, p):
        """if_statement : IF LPAREN expression RPAREN statement
                        | IF LPAREN expression RPAREN statement ELSE statement"""
        if len(p) == 6:
            p[0] = IfStatement(p[3], p[5], None, lineno=p.lineno(1))
        else:
            p[0] = IfStatement(p[3], p[5], p[7], lineno=p.lineno(1))

    def p_while_statement(self, p):
        """while_statement : WHILE LPAREN expression RPAREN statement"""
        p[0] = WhileStatement(p[3], p[5], lineno=p.lineno(1))

    def p_for_statement(self, p):
        """for_statement : FOR LPAREN declaration_statement expression SEMICOLON assignment_statement RPAREN statement"""
        p[0] = ForStatement(p[3], p[4], p[6], p[8], lineno=p.lineno(1))

    def p_function_declaration(self, p):
        """function_declaration : FUNCTION ID LPAREN parameter_list RPAREN COLON type block_statement
                                | FUNCTION ID LPAREN RPAREN COLON type block_statement"""
        if len(p) == 9:
            p[0] = FunctionDecl(p[2], p[4], p[7], p[8], lineno=p.lineno(1))
        else:
            p[0] = FunctionDecl(p[2], [], p[6], p[7], lineno=p.lineno(1))

    def p_parameter_list(self, p):
        """parameter_list : parameter_list COMMA parameter
                          | parameter"""
        if len(p) == 4:
            p[0] = p[1] + [p[3]]
        else:
            p[0] = [p[1]]

    def p_parameter(self, p):
        """parameter : type ID"""
        p[0] = (p[1], p[2])

    def p_return_statement(self, p):
        """return_statement : RETURN expression SEMICOLON
                            | RETURN SEMICOLON"""
        if len(p) == 4:
            p[0] = ReturnStatement(p[2], lineno=p.lineno(1))
        else:
            p[0] = ReturnStatement(None, lineno=p.lineno(1))

    def p_print_statement(self, p):
        """print_statement : PRINT LPAREN expression_list RPAREN SEMICOLON
                           | PRINT LPAREN RPAREN SEMICOLON"""
        if len(p) == 6:
            p[0] = PrintStatement(p[3], lineno=p.lineno(1))
        else:
            p[0] = PrintStatement([], lineno=p.lineno(1))

    def p_expression_statement(self, p):
        """expression_statement : expression SEMICOLON"""
        p[0] = ExpressionStatement(p[1], lineno=p.lineno(2))

    def p_block_statement(self, p):
        """block_statement : LBRACE statement_list RBRACE
                           | LBRACE RBRACE"""
        if len(p) == 4:
            p[0] = Block(p[2], lineno=p.lineno(1))
        else:
            p[0] = Block([], lineno=p.lineno(1))

    def p_break_statement(self, p):
        """break_statement : BREAK SEMICOLON"""
        p[0] = BreakStatement(lineno=p.lineno(1))

    def p_continue_statement(self, p):
        """continue_statement : CONTINUE SEMICOLON"""
        p[0] = ContinueStatement(lineno=p.lineno(1))

    def p_expression_list(self, p):
        """expression_list : expression_list COMMA expression
                           | expression"""
        if len(p) == 4:
            p[0] = p[1] + [p[3]]
        else:
            p[0] = [p[1]]

    def p_expression_logical_or(self, p):
        """expression : expression OR expression"""
        p[0] = BinaryOp('or', p[1], p[3], lineno=p.lineno(2))

    def p_expression_logical_and(self, p):
        """expression : expression AND expression"""
        p[0] = BinaryOp('and', p[1], p[3], lineno=p.lineno(2))

    def p_expression_equality(self, p):
        """expression : expression EQ expression
                      | expression NE expression"""
        p[0] = BinaryOp(p[2], p[1], p[3], lineno=p.lineno(2))

    def p_expression_comparison(self, p):
        """expression : expression LT expression
                      | expression GT expression
                      | expression LE expression
                      | expression GE expression"""
        p[0] = BinaryOp(p[2], p[1], p[3], lineno=p.lineno(2))

    def p_expression_binop(self, p):
        """expression : expression PLUS expression
                      | expression MINUS expression
                      | expression TIMES expression
                      | expression DIVIDE expression
                      | expression MODULO expression"""
        p[0] = BinaryOp(p[2], p[1], p[3], lineno=p.lineno(2))

    def p_expression_unary(self, p):
        """expression : NOT expression
                      | MINUS expression %prec UMINUS
                      | PLUS expression %prec UPLUS"""
        p[0] = UnaryOp(p[1], p[2], lineno=p.lineno(1))

    def p_expression_group(self, p):
        """expression : LPAREN expression RPAREN"""
        p[0] = p[2]

    def p_expression_integer(self, p):
        """expression : INTEGER"""
        p[0] = Literal(p[1], 'int', lineno=p.lineno(1))

    def p_expression_float(self, p):
        """expression : FLOAT"""
        p[0] = Literal(p[1], 'float', lineno=p.lineno(1))

    def p_expression_string(self, p):
        """expression : STRING"""
        p[0] = Literal(p[1], 'string', lineno=p.lineno(1))

    def p_expression_boolean(self, p):
        """expression : TRUE
                      | FALSE"""
        p[0] = Literal(p[1] == 'true', 'bool', lineno=p.lineno(1))

    def p_expression_id(self, p):
        """expression : ID"""
        p[0] = Identifier(p[1], lineno=p.lineno(1))

    def p_expression_function_call(self, p):
        """expression : ID LPAREN expression_list RPAREN
                      | ID LPAREN RPAREN"""
        if len(p) == 5:
            p[0] = FunctionCall(p[1], p[3], lineno=p.lineno(1))
        else:
            p[0] = FunctionCall(p[1], [], lineno=p.lineno(1))

    def p_type(self, p):
        """type : INT_TYPE
                | FLOAT_TYPE
                | STRING_TYPE
                | BOOL_TYPE"""
        p[0] = p[1]

    def p_error(self, p):
        if p:
            error_msg = f"Syntax error at token {p.type} ('{p.value}') at line {p.lineno}"
            self.errors.append(error_msg)
            print(error_msg)
        else:
            error_msg = "Syntax error at EOF"
            self.errors.append(error_msg)
            print(error_msg)

    def build(self, **kwargs):
        """Build the parser"""
        self.parser = yacc.yacc(module=self, **kwargs)
        return self.parser

    def parse(self, data):
        """Parse input data and return AST"""
        self.errors = []
        result = self.parser.parse(data, lexer=self.lexer.lexer)
        return result


def main():
    """Test the parser"""
    parser = Parser()
    parser.build()

    test_code = '''
    int x = 10;
    int y = 20;
    int sum = x + y;
    print(sum);

    function factorial(int n) : int {
        if (n <= 1) {
            return 1;
        } else {
            return n * factorial(n - 1);
        }
    }

    int result = factorial(5);
    print(result);
    '''

    print("Testing Parser:")
    print("=" * 50)
    ast = parser.parse(test_code)
    if ast:
        print("Parsing successful!")
        print(f"AST root: {ast}")
        print(f"Number of statements: {len(ast.statements)}")
    else:
        print("Parsing failed!")


if __name__ == '__main__':
    main()

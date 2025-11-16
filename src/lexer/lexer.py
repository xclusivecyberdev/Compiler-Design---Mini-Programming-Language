"""
Lexical Analyzer (Tokenizer) for SimpleLang
Uses PLY (Python Lex-Yacc) for tokenization
"""

import ply.lex as lex


class Lexer:
    """Lexical analyzer for SimpleLang"""

    # Reserved keywords
    reserved = {
        'int': 'INT_TYPE',
        'float': 'FLOAT_TYPE',
        'string': 'STRING_TYPE',
        'bool': 'BOOL_TYPE',
        'true': 'TRUE',
        'false': 'FALSE',
        'if': 'IF',
        'else': 'ELSE',
        'while': 'WHILE',
        'for': 'FOR',
        'break': 'BREAK',
        'continue': 'CONTINUE',
        'function': 'FUNCTION',
        'return': 'RETURN',
        'print': 'PRINT',
        'and': 'AND',
        'or': 'OR',
        'not': 'NOT',
    }

    # List of token names
    tokens = [
        'ID',
        'INTEGER',
        'FLOAT',
        'STRING',

        # Operators
        'PLUS',
        'MINUS',
        'TIMES',
        'DIVIDE',
        'MODULO',
        'ASSIGN',

        # Comparison operators
        'EQ',
        'NE',
        'LT',
        'GT',
        'LE',
        'GE',

        # Delimiters
        'LPAREN',
        'RPAREN',
        'LBRACE',
        'RBRACE',
        'SEMICOLON',
        'COMMA',
        'COLON',
    ] + list(reserved.values())

    # Regular expression rules for simple tokens
    t_PLUS = r'\+'
    t_MINUS = r'-'
    t_TIMES = r'\*'
    t_DIVIDE = r'/'
    t_MODULO = r'%'
    t_ASSIGN = r'='

    t_EQ = r'=='
    t_NE = r'!='
    t_LT = r'<'
    t_GT = r'>'
    t_LE = r'<='
    t_GE = r'>='

    t_LPAREN = r'\('
    t_RPAREN = r'\)'
    t_LBRACE = r'\{'
    t_RBRACE = r'\}'
    t_SEMICOLON = r';'
    t_COMMA = r','
    t_COLON = r':'

    # Ignored characters (whitespace)
    t_ignore = ' \t'

    def __init__(self):
        self.lexer = None
        self.errors = []

    def t_FLOAT(self, t):
        r'\d+\.\d+'
        t.value = float(t.value)
        return t

    def t_INTEGER(self, t):
        r'\d+'
        t.value = int(t.value)
        return t

    def t_STRING(self, t):
        r'"([^"\\]|\\.)*"'
        # Remove quotes and handle escape sequences
        t.value = t.value[1:-1].replace('\\n', '\n').replace('\\t', '\t').replace('\\"', '"')
        return t

    def t_ID(self, t):
        r'[a-zA-Z_][a-zA-Z0-9_]*'
        # Check if it's a reserved keyword
        t.type = self.reserved.get(t.value, 'ID')
        return t

    def t_newline(self, t):
        r'\n+'
        t.lexer.lineno += len(t.value)

    def t_COMMENT(self, t):
        r'\#.*'
        pass  # Ignore comments

    def t_error(self, t):
        error_msg = f"Illegal character '{t.value[0]}' at line {t.lineno}"
        self.errors.append(error_msg)
        t.lexer.skip(1)

    def build(self, **kwargs):
        """Build the lexer"""
        self.lexer = lex.lex(module=self, **kwargs)
        return self.lexer

    def tokenize(self, data):
        """Tokenize input data and return list of tokens"""
        self.errors = []
        self.lexer.input(data)
        tokens = []
        while True:
            tok = self.lexer.token()
            if not tok:
                break
            tokens.append(tok)
        return tokens

    def test(self, data):
        """Test the lexer with input data"""
        self.lexer.input(data)
        while True:
            tok = self.lexer.token()
            if not tok:
                break
            print(tok)


def main():
    """Test the lexer"""
    lexer = Lexer()
    lexer.build()

    test_code = '''
    int x = 10;
    float y = 3.14;
    string name = "SimpleLang";
    bool flag = true;

    if (x > 5) {
        print("x is greater than 5");
    }

    function add(int a, int b) : int {
        return a + b;
    }
    '''

    print("Testing Lexer:")
    print("=" * 50)
    lexer.test(test_code)


if __name__ == '__main__':
    main()

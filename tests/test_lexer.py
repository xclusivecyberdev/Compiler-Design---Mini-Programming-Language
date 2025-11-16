"""
Unit tests for the Lexer
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.lexer.lexer import Lexer


def test_keywords():
    """Test keyword recognition"""
    lexer = Lexer()
    lexer.build()

    code = "int float string bool if else while for function return print"
    tokens = lexer.tokenize(code)

    expected_types = ['INT_TYPE', 'FLOAT_TYPE', 'STRING_TYPE', 'BOOL_TYPE',
                      'IF', 'ELSE', 'WHILE', 'FOR', 'FUNCTION', 'RETURN', 'PRINT']

    assert len(tokens) == len(expected_types)
    for token, expected in zip(tokens, expected_types):
        assert token.type == expected


def test_literals():
    """Test literal recognition"""
    lexer = Lexer()
    lexer.build()

    code = '42 3.14 "hello" true false'
    tokens = lexer.tokenize(code)

    assert tokens[0].type == 'INTEGER'
    assert tokens[0].value == 42

    assert tokens[1].type == 'FLOAT'
    assert tokens[1].value == 3.14

    assert tokens[2].type == 'STRING'
    assert tokens[2].value == 'hello'

    assert tokens[3].type == 'TRUE'
    assert tokens[4].type == 'FALSE'


def test_operators():
    """Test operator recognition"""
    lexer = Lexer()
    lexer.build()

    code = "+ - * / % = == != < > <= >="
    tokens = lexer.tokenize(code)

    expected_types = ['PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'MODULO',
                      'ASSIGN', 'EQ', 'NE', 'LT', 'GT', 'LE', 'GE']

    assert len(tokens) == len(expected_types)
    for token, expected in zip(tokens, expected_types):
        assert token.type == expected


def test_identifiers():
    """Test identifier recognition"""
    lexer = Lexer()
    lexer.build()

    code = "x myVar _private variable123"
    tokens = lexer.tokenize(code)

    assert all(token.type == 'ID' for token in tokens)
    assert tokens[0].value == 'x'
    assert tokens[1].value == 'myVar'
    assert tokens[2].value == '_private'
    assert tokens[3].value == 'variable123'


def test_comments():
    """Test comment handling"""
    lexer = Lexer()
    lexer.build()

    code = """
    int x = 5;  # This is a comment
    # Another comment
    int y = 10;
    """
    tokens = lexer.tokenize(code)

    # Comments should be ignored
    assert 'COMMENT' not in [token.type for token in tokens]


def test_simple_program():
    """Test a simple program"""
    lexer = Lexer()
    lexer.build()

    code = """
    int x = 10;
    print(x);
    """
    tokens = lexer.tokenize(code)

    expected_types = ['INT_TYPE', 'ID', 'ASSIGN', 'INTEGER', 'SEMICOLON',
                      'PRINT', 'LPAREN', 'ID', 'RPAREN', 'SEMICOLON']

    assert len(tokens) == len(expected_types)
    for token, expected in zip(tokens, expected_types):
        assert token.type == expected


if __name__ == '__main__':
    test_keywords()
    test_literals()
    test_operators()
    test_identifiers()
    test_comments()
    test_simple_program()
    print("All lexer tests passed!")

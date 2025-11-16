"""
Unit tests for the Parser
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.parser.parser import Parser
from src.ast_nodes import *


def test_declaration():
    """Test variable declaration parsing"""
    parser = Parser()
    parser.build()

    code = "int x = 5;"
    ast = parser.parse(code)

    assert ast is not None
    assert len(ast.statements) == 1
    assert isinstance(ast.statements[0], Declaration)
    assert ast.statements[0].type_name == 'int'
    assert ast.statements[0].name == 'x'


def test_assignment():
    """Test assignment parsing"""
    parser = Parser()
    parser.build()

    code = """
    int x = 5;
    x = 10;
    """
    ast = parser.parse(code)

    assert ast is not None
    assert len(ast.statements) == 2
    assert isinstance(ast.statements[1], Assignment)
    assert ast.statements[1].name == 'x'


def test_binary_operations():
    """Test binary operation parsing"""
    parser = Parser()
    parser.build()

    code = "int x = 5 + 3;"
    ast = parser.parse(code)

    assert ast is not None
    decl = ast.statements[0]
    assert isinstance(decl.value, BinaryOp)
    assert decl.value.op == '+'


def test_if_statement():
    """Test if statement parsing"""
    parser = Parser()
    parser.build()

    code = """
    if (x > 5) {
        print(x);
    }
    """
    ast = parser.parse(code)

    assert ast is not None
    assert len(ast.statements) == 1
    assert isinstance(ast.statements[0], IfStatement)


def test_while_loop():
    """Test while loop parsing"""
    parser = Parser()
    parser.build()

    code = """
    while (x < 10) {
        x = x + 1;
    }
    """
    ast = parser.parse(code)

    assert ast is not None
    assert len(ast.statements) == 1
    assert isinstance(ast.statements[0], WhileStatement)


def test_function_declaration():
    """Test function declaration parsing"""
    parser = Parser()
    parser.build()

    code = """
    function add(int a, int b) : int {
        return a + b;
    }
    """
    ast = parser.parse(code)

    assert ast is not None
    assert len(ast.statements) == 1
    func = ast.statements[0]
    assert isinstance(func, FunctionDecl)
    assert func.name == 'add'
    assert len(func.params) == 2
    assert func.return_type == 'int'


def test_function_call():
    """Test function call parsing"""
    parser = Parser()
    parser.build()

    code = "int result = add(5, 3);"
    ast = parser.parse(code)

    assert ast is not None
    decl = ast.statements[0]
    assert isinstance(decl.value, FunctionCall)
    assert decl.value.name == 'add'
    assert len(decl.value.args) == 2


def test_complex_expression():
    """Test complex expression parsing"""
    parser = Parser()
    parser.build()

    code = "int x = (5 + 3) * 2 - 1;"
    ast = parser.parse(code)

    assert ast is not None
    decl = ast.statements[0]
    # Should parse correctly with proper precedence
    assert isinstance(decl.value, BinaryOp)


if __name__ == '__main__':
    test_declaration()
    test_assignment()
    test_binary_operations()
    test_if_statement()
    test_while_loop()
    test_function_declaration()
    test_function_call()
    test_complex_expression()
    print("All parser tests passed!")

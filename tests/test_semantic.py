"""
Unit tests for the Semantic Analyzer
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.parser.parser import Parser
from src.semantic.semantic_analyzer import SemanticAnalyzer


def test_valid_program():
    """Test semantic analysis of valid program"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = """
    int x = 5;
    int y = 10;
    int sum = x + y;
    """
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is True
    assert len(analyzer.errors) == 0


def test_undefined_variable():
    """Test error on undefined variable"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = "int x = y + 5;"
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is False
    assert len(analyzer.errors) > 0


def test_type_mismatch():
    """Test error on type mismatch"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = 'int x = "hello";'
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is False
    assert len(analyzer.errors) > 0


def test_int_to_float_conversion():
    """Test valid int to float conversion"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = """
    int x = 5;
    float y = x;
    """
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is True


def test_function_type_checking():
    """Test function parameter type checking"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = """
    function add(int a, int b) : int {
        return a + b;
    }

    int result = add(5, 3);
    """
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is True


def test_return_type_mismatch():
    """Test error on return type mismatch"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = """
    function getValue() : int {
        return "hello";
    }
    """
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is False


def test_break_outside_loop():
    """Test error on break outside loop"""
    parser = Parser()
    parser.build()
    analyzer = SemanticAnalyzer()

    code = """
    int x = 5;
    break;
    """
    ast = parser.parse(code)
    result = analyzer.analyze(ast)

    assert result is False


if __name__ == '__main__':
    test_valid_program()
    test_undefined_variable()
    test_type_mismatch()
    test_int_to_float_conversion()
    test_function_type_checking()
    test_return_type_mismatch()
    test_break_outside_loop()
    print("All semantic analyzer tests passed!")

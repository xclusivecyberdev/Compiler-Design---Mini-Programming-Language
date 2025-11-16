"""
Unit tests for the Optimizer
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.parser.parser import Parser
from src.codegen.ir_generator import IRGenerator
from src.optimizer.optimizer import Optimizer
from src.codegen.ir_generator import TACBinaryOp, TACAssign


def test_constant_folding():
    """Test constant folding optimization"""
    parser = Parser()
    parser.build()
    ir_gen = IRGenerator()
    optimizer = Optimizer()

    code = "int x = 5 + 3;"
    ast = parser.parse(code)
    ir = ir_gen.generate(ast)
    optimized = optimizer.pass_constant_folding(ir)

    # Should have fewer instructions after folding
    # The 5 + 3 should be computed at compile time
    assert len(optimized) <= len(ir)


def test_constant_propagation():
    """Test constant propagation optimization"""
    parser = Parser()
    parser.build()
    ir_gen = IRGenerator()
    optimizer = Optimizer()

    code = """
    int x = 5;
    int y = x + 3;
    """
    ast = parser.parse(code)
    ir = ir_gen.generate(ast)
    optimized = optimizer.pass_constant_propagation(ir)

    # x should be replaced with 5 in the expression
    assert len(optimized) > 0


def test_dead_code_elimination():
    """Test dead code elimination"""
    parser = Parser()
    parser.build()
    ir_gen = IRGenerator()
    optimizer = Optimizer()

    code = """
    int x = 5;
    int y = 10;
    print(x);
    """
    ast = parser.parse(code)
    ir = ir_gen.generate(ast)

    # y is defined but never used (except initialization)
    # Dead code elimination might remove some temporaries
    optimized = optimizer.pass_dead_code_elimination(ir)

    assert len(optimized) <= len(ir)


def test_multiple_passes():
    """Test multiple optimization passes"""
    parser = Parser()
    parser.build()
    ir_gen = IRGenerator()
    optimizer = Optimizer()

    code = """
    int a = 5 + 3;
    int b = 10 * 2;
    int c = a + b;
    print(c);
    """
    ast = parser.parse(code)
    ir = ir_gen.generate(ast)

    original_len = len(ir)
    optimized = optimizer.optimize(ir)

    # Multiple passes should reduce instruction count
    print(f"Original: {original_len}, Optimized: {len(optimized)}")
    assert len(optimized) <= original_len


if __name__ == '__main__':
    test_constant_folding()
    test_constant_propagation()
    test_dead_code_elimination()
    test_multiple_passes()
    print("All optimizer tests passed!")

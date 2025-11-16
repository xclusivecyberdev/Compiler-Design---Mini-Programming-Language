"""
Optimizer for SimpleLang
Performs optimization passes on intermediate representation
"""

from src.codegen.ir_generator import *


class Optimizer:
    """IR optimizer with multiple optimization passes"""

    def __init__(self):
        self.constants = {}
        self.used_vars = set()

    def optimize(self, instructions, passes=None):
        """Run optimization passes on IR"""
        if passes is None:
            passes = ['constant_folding', 'constant_propagation', 'dead_code_elimination']

        optimized = instructions
        changed = True
        iteration = 0
        max_iterations = 10

        while changed and iteration < max_iterations:
            changed = False
            iteration += 1

            for pass_name in passes:
                before_len = len(optimized)
                optimized = self.run_pass(pass_name, optimized)
                if len(optimized) != before_len:
                    changed = True

        return optimized

    def run_pass(self, pass_name, instructions):
        """Run a specific optimization pass"""
        method_name = f'pass_{pass_name}'
        optimizer_pass = getattr(self, method_name, None)
        if optimizer_pass:
            return optimizer_pass(instructions)
        return instructions

    def pass_constant_folding(self, instructions):
        """Constant folding optimization pass"""
        optimized = []

        for instr in instructions:
            if isinstance(instr, TACBinaryOp):
                # Try to fold constant binary operations
                left_val = self.get_constant_value(instr.left)
                right_val = self.get_constant_value(instr.right)

                if left_val is not None and right_val is not None:
                    result = self.evaluate_binary_op(instr.op, left_val, right_val)
                    if result is not None:
                        optimized.append(TACAssign(instr.result, str(result)))
                        self.constants[instr.result] = result
                        continue

            elif isinstance(instr, TACUnaryOp):
                # Try to fold constant unary operations
                operand_val = self.get_constant_value(instr.operand)

                if operand_val is not None:
                    result = self.evaluate_unary_op(instr.op, operand_val)
                    if result is not None:
                        optimized.append(TACAssign(instr.result, str(result)))
                        self.constants[instr.result] = result
                        continue

            elif isinstance(instr, TACAssign):
                # Track constant assignments
                const_val = self.get_constant_value(instr.source)
                if const_val is not None:
                    self.constants[instr.dest] = const_val

            optimized.append(instr)

        return optimized

    def pass_constant_propagation(self, instructions):
        """Constant propagation optimization pass"""
        optimized = []
        constants = {}

        for instr in instructions:
            if isinstance(instr, TACAssign):
                # Track constant values
                const_val = self.get_constant_value(instr.source)
                if const_val is not None:
                    constants[instr.dest] = const_val
                else:
                    # Remove from constants if assigned non-constant value
                    if instr.dest in constants:
                        del constants[instr.dest]

                optimized.append(instr)

            elif isinstance(instr, TACBinaryOp):
                # Propagate constants in binary operations
                left = instr.left
                right = instr.right

                if left in constants:
                    left = str(constants[left])
                if right in constants:
                    right = str(constants[right])

                new_instr = TACBinaryOp(instr.op, instr.result, left, right)
                optimized.append(new_instr)

                # Remove result from constants (will be recomputed)
                if instr.result in constants:
                    del constants[instr.result]

            elif isinstance(instr, TACUnaryOp):
                # Propagate constants in unary operations
                operand = instr.operand
                if operand in constants:
                    operand = str(constants[operand])

                new_instr = TACUnaryOp(instr.op, instr.result, operand)
                optimized.append(new_instr)

                if instr.result in constants:
                    del constants[instr.result]

            elif isinstance(instr, (TACFunctionBegin, TACFunctionEnd)):
                # Clear constants at function boundaries
                constants = {}
                optimized.append(instr)

            else:
                optimized.append(instr)

        return optimized

    def pass_dead_code_elimination(self, instructions):
        """Dead code elimination optimization pass"""
        # First pass: mark used variables
        used_vars = set()
        labels_referenced = set()

        for instr in instructions:
            if isinstance(instr, TACAssign):
                if isinstance(instr.source, str) and not self.is_constant(instr.source):
                    used_vars.add(instr.source)

            elif isinstance(instr, TACBinaryOp):
                if not self.is_constant(instr.left):
                    used_vars.add(instr.left)
                if not self.is_constant(instr.right):
                    used_vars.add(instr.right)

            elif isinstance(instr, TACUnaryOp):
                if not self.is_constant(instr.operand):
                    used_vars.add(instr.operand)

            elif isinstance(instr, (TACReturn, TACPrint)):
                if instr.value and not self.is_constant(instr.value):
                    used_vars.add(instr.value)

            elif isinstance(instr, TACParam):
                if not self.is_constant(instr.param):
                    used_vars.add(instr.param)

            elif isinstance(instr, (TACIfGoto, TACIfFalseGoto)):
                if not self.is_constant(instr.condition):
                    used_vars.add(instr.condition)
                labels_referenced.add(instr.label)

            elif isinstance(instr, TACGoto):
                labels_referenced.add(instr.label)

        # Second pass: remove unused assignments
        optimized = []
        for instr in instructions:
            # Keep instruction if:
            # 1. It's not an assignment
            # 2. It's an assignment to a used variable
            # 3. It's a label that's referenced
            # 4. It has side effects (function calls, prints, etc.)

            if isinstance(instr, TACAssign):
                if instr.dest in used_vars or instr.dest.startswith('t') is False:
                    # Keep assignments to used vars or non-temporary vars
                    optimized.append(instr)
                # else: dead code, skip it

            elif isinstance(instr, (TACBinaryOp, TACUnaryOp)):
                if instr.result in used_vars or not instr.result.startswith('t'):
                    optimized.append(instr)
                # else: dead code, skip it

            elif isinstance(instr, TACLabel):
                # Keep labels that are referenced or might be needed
                if instr.label in labels_referenced:
                    optimized.append(instr)

            else:
                # Keep everything else (control flow, function calls, etc.)
                optimized.append(instr)

        return optimized

    def get_constant_value(self, value):
        """Get constant value if value is a constant"""
        if isinstance(value, (int, float)):
            return value

        if isinstance(value, str):
            # Try to parse as number
            try:
                if '.' in value:
                    return float(value)
                else:
                    return int(value)
            except ValueError:
                # Check if it's a known constant variable
                if value in self.constants:
                    return self.constants[value]

        return None

    def is_constant(self, value):
        """Check if value is a constant"""
        if isinstance(value, (int, float, bool)):
            return True

        if isinstance(value, str):
            # String literals or numeric literals
            if value.startswith('"') and value.endswith('"'):
                return True
            if value in ['true', 'false']:
                return True
            try:
                float(value)
                return True
            except ValueError:
                pass

        return False

    def evaluate_binary_op(self, op, left, right):
        """Evaluate a binary operation on constants"""
        try:
            if op == '+':
                return left + right
            elif op == '-':
                return left - right
            elif op == '*':
                return left * right
            elif op == '/':
                if right == 0:
                    return None
                return left / right if isinstance(left, float) or isinstance(right, float) else left // right
            elif op == '%':
                if right == 0:
                    return None
                return left % right
            elif op == '<':
                return left < right
            elif op == '>':
                return left > right
            elif op == '<=':
                return left <= right
            elif op == '>=':
                return left >= right
            elif op == '==':
                return left == right
            elif op == '!=':
                return left != right
            elif op == 'and':
                return left and right
            elif op == 'or':
                return left or right
        except (TypeError, ZeroDivisionError):
            return None

        return None

    def evaluate_unary_op(self, op, operand):
        """Evaluate a unary operation on a constant"""
        try:
            if op == '-':
                return -operand
            elif op == '+':
                return +operand
            elif op == 'not':
                return not operand
        except TypeError:
            return None

        return None

    def print_optimization_stats(self, original, optimized):
        """Print optimization statistics"""
        print(f"\nOptimization Statistics:")
        print(f"Original instructions: {len(original)}")
        print(f"Optimized instructions: {len(optimized)}")
        print(f"Reduction: {len(original) - len(optimized)} instructions ({100 * (len(original) - len(optimized)) / len(original):.1f}%)")

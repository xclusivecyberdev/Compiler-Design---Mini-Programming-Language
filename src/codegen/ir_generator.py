"""
Intermediate Representation (IR) Generator for SimpleLang
Generates Three-Address Code (TAC) from AST
"""

from src.ast_nodes import *


class TACInstruction:
    """Base class for Three-Address Code instructions"""
    def __str__(self):
        return self.__class__.__name__


class TACBinaryOp(TACInstruction):
    """Binary operation: result = left op right"""
    def __init__(self, op, result, left, right):
        self.op = op
        self.result = result
        self.left = left
        self.right = right

    def __str__(self):
        return f"{self.result} = {self.left} {self.op} {self.right}"


class TACUnaryOp(TACInstruction):
    """Unary operation: result = op operand"""
    def __init__(self, op, result, operand):
        self.op = op
        self.result = result
        self.operand = operand

    def __str__(self):
        return f"{self.result} = {self.op} {self.operand}"


class TACAssign(TACInstruction):
    """Assignment: dest = source"""
    def __init__(self, dest, source):
        self.dest = dest
        self.source = source

    def __str__(self):
        return f"{self.dest} = {self.source}"


class TACLabel(TACInstruction):
    """Label: L1:"""
    def __init__(self, label):
        self.label = label

    def __str__(self):
        return f"{self.label}:"


class TACGoto(TACInstruction):
    """Unconditional jump: goto L1"""
    def __init__(self, label):
        self.label = label

    def __str__(self):
        return f"goto {self.label}"


class TACIfGoto(TACInstruction):
    """Conditional jump: if condition goto label"""
    def __init__(self, condition, label):
        self.condition = condition
        self.label = label

    def __str__(self):
        return f"if {self.condition} goto {self.label}"


class TACIfFalseGoto(TACInstruction):
    """Conditional jump: if not condition goto label"""
    def __init__(self, condition, label):
        self.condition = condition
        self.label = label

    def __str__(self):
        return f"ifFalse {self.condition} goto {self.label}"


class TACParam(TACInstruction):
    """Function parameter: param x"""
    def __init__(self, param):
        self.param = param

    def __str__(self):
        return f"param {self.param}"


class TACCall(TACInstruction):
    """Function call: result = call function, n"""
    def __init__(self, result, function, n_args):
        self.result = result
        self.function = function
        self.n_args = n_args

    def __str__(self):
        if self.result:
            return f"{self.result} = call {self.function}, {self.n_args}"
        return f"call {self.function}, {self.n_args}"


class TACReturn(TACInstruction):
    """Return: return value"""
    def __init__(self, value=None):
        self.value = value

    def __str__(self):
        if self.value:
            return f"return {self.value}"
        return "return"


class TACFunctionBegin(TACInstruction):
    """Function begin: func_begin name"""
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"func_begin {self.name}"


class TACFunctionEnd(TACInstruction):
    """Function end: func_end name"""
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"func_end {self.name}"


class TACPrint(TACInstruction):
    """Print: print value"""
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return f"print {self.value}"


class IRGenerator:
    """Intermediate Representation generator"""

    def __init__(self):
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0
        self.current_function = None
        self.break_labels = []
        self.continue_labels = []

    def new_temp(self):
        """Generate a new temporary variable"""
        temp = f"t{self.temp_count}"
        self.temp_count += 1
        return temp

    def new_label(self):
        """Generate a new label"""
        label = f"L{self.label_count}"
        self.label_count += 1
        return label

    def emit(self, instruction):
        """Emit an instruction"""
        self.instructions.append(instruction)

    def generate(self, ast):
        """Generate IR from AST"""
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0
        if isinstance(ast, Program):
            for stmt in ast.statements:
                self.visit(stmt)
        return self.instructions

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
        if node.value:
            value = self.visit(node.value)
            self.emit(TACAssign(node.name, value))
        else:
            # Initialize to default value
            default_values = {'int': 0, 'float': 0.0, 'string': '""', 'bool': 'false'}
            self.emit(TACAssign(node.name, default_values.get(node.type_name, 0)))

    def visit_Assignment(self, node):
        """Visit assignment node"""
        value = self.visit(node.value)
        self.emit(TACAssign(node.name, value))

    def visit_BinaryOp(self, node):
        """Visit binary operation node"""
        left = self.visit(node.left)
        right = self.visit(node.right)
        result = self.new_temp()
        self.emit(TACBinaryOp(node.op, result, left, right))
        return result

    def visit_UnaryOp(self, node):
        """Visit unary operation node"""
        operand = self.visit(node.expr)
        result = self.new_temp()
        self.emit(TACUnaryOp(node.op, result, operand))
        return result

    def visit_Literal(self, node):
        """Visit literal node"""
        if node.type_name == 'string':
            return f'"{node.value}"'
        elif node.type_name == 'bool':
            return 'true' if node.value else 'false'
        return str(node.value)

    def visit_Identifier(self, node):
        """Visit identifier node"""
        return node.name

    def visit_IfStatement(self, node):
        """Visit if statement node"""
        condition = self.visit(node.condition)

        if node.else_stmt:
            false_label = self.new_label()
            end_label = self.new_label()

            self.emit(TACIfFalseGoto(condition, false_label))
            self.visit(node.then_stmt)
            self.emit(TACGoto(end_label))

            self.emit(TACLabel(false_label))
            self.visit(node.else_stmt)

            self.emit(TACLabel(end_label))
        else:
            end_label = self.new_label()
            self.emit(TACIfFalseGoto(condition, end_label))
            self.visit(node.then_stmt)
            self.emit(TACLabel(end_label))

    def visit_WhileStatement(self, node):
        """Visit while statement node"""
        start_label = self.new_label()
        end_label = self.new_label()

        # Save labels for break/continue
        self.break_labels.append(end_label)
        self.continue_labels.append(start_label)

        self.emit(TACLabel(start_label))
        condition = self.visit(node.condition)
        self.emit(TACIfFalseGoto(condition, end_label))
        self.visit(node.body)
        self.emit(TACGoto(start_label))
        self.emit(TACLabel(end_label))

        # Restore labels
        self.break_labels.pop()
        self.continue_labels.pop()

    def visit_ForStatement(self, node):
        """Visit for statement node"""
        # Initialize
        self.visit(node.init)

        start_label = self.new_label()
        end_label = self.new_label()
        update_label = self.new_label()

        # Save labels for break/continue
        self.break_labels.append(end_label)
        self.continue_labels.append(update_label)

        # Condition
        self.emit(TACLabel(start_label))
        condition = self.visit(node.condition)
        self.emit(TACIfFalseGoto(condition, end_label))

        # Body
        self.visit(node.body)

        # Update
        self.emit(TACLabel(update_label))
        self.visit(node.update)
        self.emit(TACGoto(start_label))

        self.emit(TACLabel(end_label))

        # Restore labels
        self.break_labels.pop()
        self.continue_labels.pop()

    def visit_FunctionDecl(self, node):
        """Visit function declaration node"""
        self.current_function = node.name
        self.emit(TACFunctionBegin(node.name))

        # Parameters are already in scope
        self.visit(node.body)

        # Add implicit return if not present
        if not self.instructions or not isinstance(self.instructions[-1], TACReturn):
            self.emit(TACReturn())

        self.emit(TACFunctionEnd(node.name))
        self.current_function = None

    def visit_FunctionCall(self, node):
        """Visit function call node"""
        # Push parameters
        for arg in node.args:
            arg_val = self.visit(arg)
            self.emit(TACParam(arg_val))

        # Call function
        result = self.new_temp()
        self.emit(TACCall(result, node.name, len(node.args)))
        return result

    def visit_ReturnStatement(self, node):
        """Visit return statement node"""
        if node.expr:
            value = self.visit(node.expr)
            self.emit(TACReturn(value))
        else:
            self.emit(TACReturn())

    def visit_PrintStatement(self, node):
        """Visit print statement node"""
        for arg in node.args:
            value = self.visit(arg)
            self.emit(TACPrint(value))

    def visit_Block(self, node):
        """Visit block node"""
        for stmt in node.statements:
            self.visit(stmt)

    def visit_BreakStatement(self, node):
        """Visit break statement node"""
        if self.break_labels:
            self.emit(TACGoto(self.break_labels[-1]))

    def visit_ContinueStatement(self, node):
        """Visit continue statement node"""
        if self.continue_labels:
            self.emit(TACGoto(self.continue_labels[-1]))

    def visit_ExpressionStatement(self, node):
        """Visit expression statement node"""
        self.visit(node.expr)

    def print_ir(self):
        """Print the intermediate representation"""
        for i, instr in enumerate(self.instructions):
            print(f"{i:4d}: {instr}")

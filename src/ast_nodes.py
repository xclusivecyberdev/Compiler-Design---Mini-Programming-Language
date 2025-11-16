"""
Abstract Syntax Tree (AST) Node Definitions
Each node represents a construct in the SimpleLang language
"""

class ASTNode:
    """Base class for all AST nodes"""
    def __init__(self, lineno=0):
        self.lineno = lineno

    def __repr__(self):
        return self.__class__.__name__


class Program(ASTNode):
    """Root node of the AST"""
    def __init__(self, statements):
        super().__init__()
        self.statements = statements


class BinaryOp(ASTNode):
    """Binary operation: left op right"""
    def __init__(self, op, left, right, lineno=0):
        super().__init__(lineno)
        self.op = op
        self.left = left
        self.right = right

    def __repr__(self):
        return f"BinaryOp({self.op})"


class UnaryOp(ASTNode):
    """Unary operation: op expr"""
    def __init__(self, op, expr, lineno=0):
        super().__init__(lineno)
        self.op = op
        self.expr = expr

    def __repr__(self):
        return f"UnaryOp({self.op})"


class Literal(ASTNode):
    """Literal value (int, float, string, bool)"""
    def __init__(self, value, type_name, lineno=0):
        super().__init__(lineno)
        self.value = value
        self.type_name = type_name

    def __repr__(self):
        return f"Literal({self.type_name}: {self.value})"


class Identifier(ASTNode):
    """Variable or function identifier"""
    def __init__(self, name, lineno=0):
        super().__init__(lineno)
        self.name = name

    def __repr__(self):
        return f"Identifier({self.name})"


class Declaration(ASTNode):
    """Variable declaration: type name = value"""
    def __init__(self, type_name, name, value=None, lineno=0):
        super().__init__(lineno)
        self.type_name = type_name
        self.name = name
        self.value = value

    def __repr__(self):
        return f"Declaration({self.type_name} {self.name})"


class Assignment(ASTNode):
    """Variable assignment: name = value"""
    def __init__(self, name, value, lineno=0):
        super().__init__(lineno)
        self.name = name
        self.value = value

    def __repr__(self):
        return f"Assignment({self.name})"


class IfStatement(ASTNode):
    """If statement: if (condition) then_stmt else else_stmt"""
    def __init__(self, condition, then_stmt, else_stmt=None, lineno=0):
        super().__init__(lineno)
        self.condition = condition
        self.then_stmt = then_stmt
        self.else_stmt = else_stmt


class WhileStatement(ASTNode):
    """While loop: while (condition) body"""
    def __init__(self, condition, body, lineno=0):
        super().__init__(lineno)
        self.condition = condition
        self.body = body


class ForStatement(ASTNode):
    """For loop: for (init; condition; update) body"""
    def __init__(self, init, condition, update, body, lineno=0):
        super().__init__(lineno)
        self.init = init
        self.condition = condition
        self.update = update
        self.body = body


class FunctionDecl(ASTNode):
    """Function declaration"""
    def __init__(self, name, params, return_type, body, lineno=0):
        super().__init__(lineno)
        self.name = name
        self.params = params  # List of (type, name) tuples
        self.return_type = return_type
        self.body = body

    def __repr__(self):
        return f"FunctionDecl({self.name})"


class FunctionCall(ASTNode):
    """Function call: name(args)"""
    def __init__(self, name, args, lineno=0):
        super().__init__(lineno)
        self.name = name
        self.args = args

    def __repr__(self):
        return f"FunctionCall({self.name})"


class ReturnStatement(ASTNode):
    """Return statement: return expr"""
    def __init__(self, expr=None, lineno=0):
        super().__init__(lineno)
        self.expr = expr


class PrintStatement(ASTNode):
    """Print statement: print(args)"""
    def __init__(self, args, lineno=0):
        super().__init__(lineno)
        self.args = args


class Block(ASTNode):
    """Block of statements: { statements }"""
    def __init__(self, statements, lineno=0):
        super().__init__(lineno)
        self.statements = statements


class BreakStatement(ASTNode):
    """Break statement"""
    def __init__(self, lineno=0):
        super().__init__(lineno)


class ContinueStatement(ASTNode):
    """Continue statement"""
    def __init__(self, lineno=0):
        super().__init__(lineno)


class ExpressionStatement(ASTNode):
    """Expression used as a statement"""
    def __init__(self, expr, lineno=0):
        super().__init__(lineno)
        self.expr = expr

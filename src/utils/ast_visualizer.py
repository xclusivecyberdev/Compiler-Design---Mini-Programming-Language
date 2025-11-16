"""
AST Visualizer for SimpleLang
Generates visual representations of the Abstract Syntax Tree
"""

try:
    import graphviz
    GRAPHVIZ_AVAILABLE = True
except ImportError:
    GRAPHVIZ_AVAILABLE = False

from src.ast_nodes import *


class ASTVisualizer:
    """Visualize AST using Graphviz"""

    def __init__(self):
        self.graph = None
        self.node_count = 0

    def visualize(self, ast, output_file='ast', format='png', view=False):
        """Visualize AST and save to file"""
        if not GRAPHVIZ_AVAILABLE:
            print("Warning: graphviz not available. Please install: pip install graphviz")
            return None

        self.graph = graphviz.Digraph(comment='Abstract Syntax Tree')
        self.graph.attr(rankdir='TB')
        self.graph.attr('node', shape='box', style='rounded')
        self.node_count = 0

        # Visit the AST
        self.visit(ast, None)

        # Save and render
        try:
            self.graph.render(output_file, format=format, cleanup=True, view=view)
            print(f"AST visualization saved to {output_file}.{format}")
            return f"{output_file}.{format}"
        except Exception as e:
            print(f"Error rendering graph: {e}")
            return None

    def new_node_id(self):
        """Generate a unique node ID"""
        node_id = f"node{self.node_count}"
        self.node_count += 1
        return node_id

    def visit(self, node, parent_id):
        """Visit a node in the AST"""
        if node is None:
            return None

        method_name = f'visit_{node.__class__.__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node, parent_id)

    def generic_visit(self, node, parent_id):
        """Default visitor for unknown node types"""
        node_id = self.new_node_id()
        self.graph.node(node_id, str(node))

        if parent_id:
            self.graph.edge(parent_id, node_id)

        return node_id

    def visit_Program(self, node, parent_id):
        """Visit program node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'Program', style='filled', fillcolor='lightblue')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        for stmt in node.statements:
            self.visit(stmt, node_id)

        return node_id

    def visit_BinaryOp(self, node, parent_id):
        """Visit binary operation node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, f'BinaryOp\\n{node.op}', style='filled', fillcolor='lightyellow')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        left_id = self.visit(node.left, node_id)
        self.graph.edge(node_id, left_id, label='left')

        right_id = self.visit(node.right, node_id)
        self.graph.edge(node_id, right_id, label='right')

        return node_id

    def visit_UnaryOp(self, node, parent_id):
        """Visit unary operation node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, f'UnaryOp\\n{node.op}', style='filled', fillcolor='lightyellow')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        self.visit(node.expr, node_id)

        return node_id

    def visit_Literal(self, node, parent_id):
        """Visit literal node"""
        node_id = self.new_node_id()
        label = f'Literal\\n{node.type_name}\\n{repr(node.value)}'
        self.graph.node(node_id, label, style='filled', fillcolor='lightgreen')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        return node_id

    def visit_Identifier(self, node, parent_id):
        """Visit identifier node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, f'ID\\n{node.name}', style='filled', fillcolor='lightcyan')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        return node_id

    def visit_Declaration(self, node, parent_id):
        """Visit declaration node"""
        node_id = self.new_node_id()
        label = f'Declaration\\n{node.type_name} {node.name}'
        self.graph.node(node_id, label, style='filled', fillcolor='lightpink')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        if node.value:
            self.visit(node.value, node_id)

        return node_id

    def visit_Assignment(self, node, parent_id):
        """Visit assignment node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, f'Assignment\\n{node.name}', style='filled', fillcolor='lightpink')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        self.visit(node.value, node_id)

        return node_id

    def visit_IfStatement(self, node, parent_id):
        """Visit if statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'If', style='filled', fillcolor='lightcoral')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        cond_id = self.visit(node.condition, node_id)
        self.graph.edge(node_id, cond_id, label='condition')

        then_id = self.visit(node.then_stmt, node_id)
        self.graph.edge(node_id, then_id, label='then')

        if node.else_stmt:
            else_id = self.visit(node.else_stmt, node_id)
            self.graph.edge(node_id, else_id, label='else')

        return node_id

    def visit_WhileStatement(self, node, parent_id):
        """Visit while statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'While', style='filled', fillcolor='lightcoral')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        cond_id = self.visit(node.condition, node_id)
        self.graph.edge(node_id, cond_id, label='condition')

        body_id = self.visit(node.body, node_id)
        self.graph.edge(node_id, body_id, label='body')

        return node_id

    def visit_ForStatement(self, node, parent_id):
        """Visit for statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'For', style='filled', fillcolor='lightcoral')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        init_id = self.visit(node.init, node_id)
        self.graph.edge(node_id, init_id, label='init')

        cond_id = self.visit(node.condition, node_id)
        self.graph.edge(node_id, cond_id, label='condition')

        update_id = self.visit(node.update, node_id)
        self.graph.edge(node_id, update_id, label='update')

        body_id = self.visit(node.body, node_id)
        self.graph.edge(node_id, body_id, label='body')

        return node_id

    def visit_FunctionDecl(self, node, parent_id):
        """Visit function declaration node"""
        node_id = self.new_node_id()
        params = ', '.join([f'{t} {n}' for t, n in node.params])
        label = f'Function\\n{node.name}\\n({params})\\n: {node.return_type}'
        self.graph.node(node_id, label, style='filled', fillcolor='lavender')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        self.visit(node.body, node_id)

        return node_id

    def visit_FunctionCall(self, node, parent_id):
        """Visit function call node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, f'Call\\n{node.name}', style='filled', fillcolor='lavender')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        for i, arg in enumerate(node.args):
            arg_id = self.visit(arg, node_id)
            self.graph.edge(node_id, arg_id, label=f'arg{i}')

        return node_id

    def visit_ReturnStatement(self, node, parent_id):
        """Visit return statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'Return', style='filled', fillcolor='lightgray')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        if node.expr:
            self.visit(node.expr, node_id)

        return node_id

    def visit_PrintStatement(self, node, parent_id):
        """Visit print statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'Print', style='filled', fillcolor='lightgray')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        for arg in node.args:
            self.visit(arg, node_id)

        return node_id

    def visit_Block(self, node, parent_id):
        """Visit block node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'Block', style='filled', fillcolor='white')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        for stmt in node.statements:
            self.visit(stmt, node_id)

        return node_id

    def visit_BreakStatement(self, node, parent_id):
        """Visit break statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'Break', style='filled', fillcolor='lightgray')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        return node_id

    def visit_ContinueStatement(self, node, parent_id):
        """Visit continue statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'Continue', style='filled', fillcolor='lightgray')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        return node_id

    def visit_ExpressionStatement(self, node, parent_id):
        """Visit expression statement node"""
        node_id = self.new_node_id()
        self.graph.node(node_id, 'ExprStmt', style='filled', fillcolor='white')

        if parent_id:
            self.graph.edge(parent_id, node_id)

        self.visit(node.expr, node_id)

        return node_id


def visualize_ast(ast, output_file='ast', format='png', view=False):
    """Convenience function to visualize an AST"""
    visualizer = ASTVisualizer()
    return visualizer.visualize(ast, output_file, format, view)

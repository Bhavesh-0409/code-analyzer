import ast

class ComplexityCheck:
    COMPLEX_NODES = (
        ast.If, ast.For, ast.While,
        ast.Try, ast.With
    )

    def __init__(self, ctx):
        self.ctx = ctx

    def run(self, node):
        if self.ctx.current_function and isinstance(node, self.COMPLEX_NODES):
            self.ctx.reports[self.ctx.current_function]["complexity"] += 1

import ast

class PerformanceCheck:
    def __init__(self, ctx):
        self.ctx = ctx

    def run(self, node):
        if not self.ctx.current_function:
            return

        if isinstance(node, (ast.For, ast.While)):
            self.ctx.loop_depth += 1
            if self.ctx.loop_depth > 1:
                self.ctx.reports[self.ctx.current_function]["performance"].append(
                    "Nested loop detected (possible O(n²))"
                )

        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute):
                if node.func.attr == "append" and self.ctx.loop_depth > 0:
                    self.ctx.reports[self.ctx.current_function]["performance"].append(
                        "list.append() inside loop"
                    )

        if isinstance(node, (ast.For, ast.While)):
            self.ctx.loop_depth -= 1

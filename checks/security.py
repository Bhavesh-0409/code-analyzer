import ast

DANGEROUS_FUNCS = {"eval", "exec"}

class SecurityCheck:
    def __init__(self, ctx):
        self.ctx = ctx

    def run(self, node):
        if not self.ctx.current_function:
            return

        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in DANGEROUS_FUNCS:
                    self.ctx.reports[self.ctx.current_function]["security"].append(
                        f"Use of dangerous function: {node.func.id}()"
                    )

            if isinstance(node.func, ast.Attribute):
                if node.func.attr == "loads":
                    self.ctx.reports[self.ctx.current_function]["security"].append(
                        "Possible unsafe deserialization (pickle.loads)"
                    )

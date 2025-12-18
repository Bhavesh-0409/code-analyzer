import ast

class DeadCodeCheck:
    def __init__(self, ctx):
        self.ctx = ctx

    def run(self, node):
        # Dead code handled at function level only
        pass

    def check_function_body(self, body):
        found_return = False

        for stmt in body:
            if found_return:
                lineno = getattr(stmt, "lineno", "?")
                self.ctx.reports[self.ctx.current_function]["dead_code"].append(
                    f"Unreachable code at line {lineno}"
                )
                continue

            if isinstance(stmt, ast.Return):
                found_return = True

import ast
from checks.complexity import ComplexityCheck
from checks.security import SecurityCheck
from checks.performance import PerformanceCheck
from checks.deadcode import DeadCodeCheck

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self, context):
        self.ctx = context
        self.checks = [
            ComplexityCheck(context),
            SecurityCheck(context),
            PerformanceCheck(context),
            DeadCodeCheck(context)
        ]

    def visit_FunctionDef(self, node):
        self.ctx.start_function(node.name)

        for check in self.checks:
            if hasattr(check, "check_function_body"):
                check.check_function_body(node.body)


        for stmt in node.body:
            self.visit(stmt)

        self.ctx.end_function()



    def generic_visit(self, node):
        for check in self.checks:
            check.run(node)
        super().generic_visit(node)

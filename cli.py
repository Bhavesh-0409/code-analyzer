import ast
import sys
from core.context import AnalysisContext
from core.analyzer import CodeAnalyzer
from report.formatter import print_report

if len(sys.argv) < 2:
    print("Usage: python cli.py <file.py>")
    sys.exit(1)

with open(sys.argv[1]) as f:
    tree = ast.parse(f.read())

ctx = AnalysisContext()
analyzer = CodeAnalyzer(ctx)
analyzer.visit(tree)

print_report(ctx.reports)

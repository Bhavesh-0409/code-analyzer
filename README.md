AST-Based Python Code Analyzer
A static code analysis tool built using Python’s Abstract Syntax Tree (AST) module to analyze Python source code without execution. The analyzer detects complexity issues, dead code, security risks, and performance anti-patterns using compiler-style analysis.

Purpose
This project explores static analysis and compiler design concepts such as AST traversal, scope management, and complexity analysis.No code is executed during analysis.

Features
- Cyclomatic Complexity Analysis: Measures the complexity of your code paths.
- Dead Code & Unused Import Detection: Identifies code that is never run.
- Security Checks:** Flags dangerous functions like `eval`, `exec`, and `shell=True`.
- Performance Anti-pattern Detection: Highlights inefficient coding practices.
- Symbol Table & Scope Tracking: Tracks variable scope and usage.
- Command-Line Interface: Easy-to-use CLI tool.

Project Structure
checks/          Analysis modules
core/            AST visitors and symbol table
report/          AST parsing utilities
tests/           Curated test files
cli.py           CLI entry point

Usage
Run the analyzer on a target file using the CLI entry point:
python cli.py tests/complex.py

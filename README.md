AST-Based Python Code Analyzer

A static code analysis tool built using Python’s Abstract Syntax Tree (AST) module to analyze Python source code without execution.
The analyzer detects complexity issues, dead code, security risks, and performance anti-patterns using compiler-style analysis.

Features

Cyclomatic complexity analysis

Dead code and unused import detection

Security checks (eval, exec, shell=True)

Performance anti-pattern detection

Symbol table and scope tracking

Command-line interface

Usage

python cli.py analyze tests/complex.py

Sample output:

Overall Code Score: 78/100
High Complexity Functions: 1
Security Warnings: 0

Project Structure

analyzers/ analysis modules
core/ AST visitors and symbol table
parser/ AST parsing utilities
tests/ curated test files
cli.py CLI entry point

Purpose

This project explores static analysis and compiler design concepts such as AST traversal, scope management, and complexity analysis.
No code is executed during analysis.
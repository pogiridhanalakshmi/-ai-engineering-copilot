# ai_core/parsers/ast_parser.py

import ast
from typing import Dict, List


class ASTParser:

    def parse_python_file(self, code: str) -> Dict:
        tree = ast.parse(code)

        classes = []
        functions = []
        imports = []

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                classes.append(node.name)

            elif isinstance(node, ast.FunctionDef):
                functions.append(node.name)

            elif isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)

        return {
            "classes": classes,
            "functions": functions,
            "imports": imports,
        }
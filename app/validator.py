import ast

ALLOWED_MODULES = {
    "math", "cmath", "statistics", "decimal", "fractions",
    "collections", "itertools", "functools", "heapq",
    "bisect", "re", "string", "random"
}

BLOCKED_CALLS = {"eval", "exec", "open", "_import_", "compile"}

def validate_code(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"Syntax Error: {e.msg}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_MODULES:
                    return False, f"Blocked import: {root}"

        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_MODULES:
                return False, f"Blocked import from: {root}"

        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BLOCKED_CALLS:
                return False, f"Blocked function: {node.func.id}"

        elif isinstance(node, ast.Attribute):
            if node.attr.startswith("__"):
                return False, "Dunder attribute access blocked"

    return True, "Valid"
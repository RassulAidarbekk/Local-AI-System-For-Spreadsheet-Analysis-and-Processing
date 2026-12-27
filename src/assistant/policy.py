"""Static check of model-written code before it runs.

This is defence in depth, NOT the security boundary. The boundary is the
container (see sandbox.py). A static check of Python can always be bypassed.
"""
import ast

ALLOWED_IMPORTS = {"pandas", "numpy", "datetime", "math", "re"}
DENIED_NAMES = {"open", "eval", "exec", "compile", "input", "__import__", "globals", "locals",
                "vars", "getattr", "setattr", "delattr", "breakpoint", "help", "exit", "quit"}
DENIED_ATTRS = {"eval", "query", "io", "os", "sys", "compat", "ctypeslib", "testing", "lib",
                "core", "load", "save", "savetxt", "loadtxt", "genfromtxt", "fromfile",
                "tofile", "memmap", "system", "popen", "ExcelWriter", "ExcelFile", "HDFStore"}
ALLOWED_TO = {"to_datetime", "to_numeric", "to_timedelta", "to_dict", "to_list", "to_frame",
              "to_numpy", "to_period", "to_timestamp", "tolist"}


def check(code):
    """Return a list of problems. An empty list means the code may be run."""
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return [f"syntax error: {e.msg} (line {e.lineno})"]
    problems = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            problems += [f"import of '{m}' is not allowed" for m in mods if m not in ALLOWED_IMPORTS]
            if isinstance(node, ast.ImportFrom):
                problems += [f"import of '{a.name}' is not allowed" for a in node.names
                             if a.name in DENIED_ATTRS or a.name.startswith(("_", "read_"))]
        elif isinstance(node, ast.Name) and (node.id in DENIED_NAMES or node.id.startswith("__")):
            problems.append(f"name '{node.id}' is not allowed")
        elif isinstance(node, ast.Attribute):
            a = node.attr
            if (a.startswith(("_", "read_")) or a in DENIED_ATTRS
                    or (a.startswith("to_") and a not in ALLOWED_TO)):
                problems.append(f"attribute '{a}' is not allowed")
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            names = {n.id for t in node.targets for n in ast.walk(t)
                     if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
            used = {n.id for n in ast.walk(node.value) if isinstance(n, ast.Name)}
            if names & {"df", "sheets"} and not used & {"df", "sheets"}:
                problems.append("do not replace df or sheets, they already hold the full data")
    if not any(isinstance(n, ast.Name) and n.id == "result" and isinstance(n.ctx, ast.Store)
               for n in ast.walk(tree)):
        problems.append("code must assign a variable named 'result'")
    return problems

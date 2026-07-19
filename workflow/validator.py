import ast

# Only these top-level modules may be imported at all
ALLOWED_IMPORTS = {"pandas", "numpy", "math", "statistics", "datetime"}

# Builtins that are never legitimate for a data-analysis script
BLOCKED_BUILTIN_CALLS = {
    "__import__", "eval", "exec", "compile",
    "getattr", "setattr", "delattr",
    "globals", "locals", "vars",
    "open", "input", "breakpoint",
}

# Method/attribute names that are dangerous regardless of the object
# they're called on (covers subprocess-style calls reached via aliasing,
# pandas' eval-engine methods, pickle deserialization, network, fs mutation)
DANGEROUS_ATTRS = {
    # process execution
    "system", "popen", "spawn", "fork", "kill",
    "run", "call", "check_output", "check_call", "Popen",
    # eval-engine / dynamic execution surfaces
    "eval", "exec", "query",
    # pickle = arbitrary code execution on load
    "read_pickle", "to_pickle",
    # network
    "urlopen", "connect", "socket",
    # filesystem mutation (reads are fine, mutation is not)
    "remove", "unlink", "rmdir", "rename", "chmod", "chown",
}


def _is_dunder(name: str) -> bool:
    return name.startswith("__") and name.endswith("__")


def validate(code: str) -> dict:
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return {"passed": False, "reason": f"Syntax error: {e}"}

    errors = []

    for node in ast.walk(tree):

        # --- Imports: allowlist only ---
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_IMPORTS:
                    errors.append(f"Disallowed import: {alias.name}")

        elif isinstance(node, ast.ImportFrom):
            top = (node.module or "").split(".")[0]
            if top not in ALLOWED_IMPORTS:
                errors.append(f"Disallowed import: {node.module}")

        # --- Calls: block dangerous builtins + dangerous method names ---
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in BLOCKED_BUILTIN_CALLS:
                    errors.append(f"Disallowed call: {node.func.id}")

            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in DANGEROUS_ATTRS:
                    errors.append(f"Disallowed method call: .{node.func.attr}()")

        # --- Dunder access: only block on attribute access, not everywhere ---
        # (catches x.__class__, x.__globals__, x.__subclasses__, etc.)
        elif isinstance(node, ast.Attribute):
            if _is_dunder(node.attr):
                errors.append(f"Disallowed dunder attribute access: {node.attr}")

    if errors:
        return {"passed": False, "reason": "; ".join(sorted(set(errors)))}
    return {"passed": True, "reason": "Validation passed."}

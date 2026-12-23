import ast
import operator
from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"

_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def calculate(expression: str) -> str:
    """Safely evaluate basic arithmetic; never uses eval()."""
    if not expression or len(expression) > 120:
        raise ValueError("Expression must contain 1–120 characters.")
    tree = ast.parse(expression, mode="eval")

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 8:
                raise ValueError("Exponent is too large.")
            result = _ALLOWED_OPERATORS[type(node.op)](left, right)
            if abs(result) > 10**12:
                raise ValueError("Result is too large.")
            return result
        if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
            return _ALLOWED_OPERATORS[type(node.op)](visit(node.operand))
        raise ValueError("Only basic arithmetic is allowed.")

    return str(visit(tree))

def lookup_document(query: str) -> str:
    """Search the small, trusted local knowledge file."""
    if not query or len(query) > 200:
        raise ValueError("Query must contain 1–200 characters.")
    path = DOCS_DIR / "knowledge.txt"
    content = path.read_text(encoding="utf-8") if path.exists() else ""
    terms = [t.lower() for t in query.split() if len(t) > 2]
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    matches = [line for line in lines if any(term in line.lower() for term in terms)]
    return "\n".join(matches[:5]) if matches else "No matching information found in the local documents."

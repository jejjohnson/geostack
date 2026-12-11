"""Evaluating cost expressions: plain arithmetic in size symbols such as ``P*C**2``,
and ``log2`` for the forms of methods that halve or recurse (``P*log2(P)``)."""

from __future__ import annotations

import ast
import math
import operator
from collections.abc import Mapping

from geokb._src.errors import CostExpressionError


# A cost that depends on the data, so that only a measurement can state it.
DATA_DEPENDENT = "data_dependent"

_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}


def evaluate(expression: str, sizes: Mapping[str, float]) -> float:
    """Evaluate an arithmetic cost expression for given sizes.

    Only numbers, size symbols, ``+ - * / **``, parentheses and ``log2`` of a
    positive value are accepted, so an entry cannot run code.

    Args:
        expression: The cost, for example ``"P*C**2 + C**3"``.
        sizes: Value of each size symbol.

    Returns:
        The cost as a number, in the unit of its axis.

    Raises:
        CostExpressionError: If the expression uses anything else, or a symbol with no
        size.

    Examples:
        >>> evaluate("P*C**2", {"P": 10, "C": 3})
        90.0
        >>> evaluate("0.10", {})
        0.1
        >>> evaluate("3*n*log2(n)", {"n": 8})
        72.0
        >>> evaluate("P*K", {"P": 10})  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ...
        CostExpressionError: no size given for 'K'
    """
    tree = ast.parse(str(expression), mode="eval")
    value = _evaluate_node(tree.body, sizes)
    return float(value)


def _evaluate_node(node: ast.expr, sizes: Mapping[str, float]) -> float:
    if isinstance(node, ast.Constant) and isinstance(node.value, int | float):
        return node.value
    if isinstance(node, ast.Name):
        if node.id not in sizes:
            raise CostExpressionError(f"no size given for {node.id!r}")
        return sizes[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        left = _evaluate_node(node.left, sizes)
        right = _evaluate_node(node.right, sizes)
        return _BINARY[type(node.op)](left, right)
    if _is_log2(node):
        argument = _evaluate_node(node.args[0], sizes)
        if argument <= 0:
            raise CostExpressionError(f"log2 of {argument}, not a positive size")
        # log₂ x
        return math.log2(argument)
    raise CostExpressionError(f"not plain arithmetic: {ast.unparse(node)!r}")


def _is_log2(node: ast.expr) -> bool:
    """Whether a node is ``log2(x)``, the one function a cost may call."""
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "log2"
        and len(node.args) == 1
        and not node.keywords
    )


def symbols(expression: str) -> set[str]:
    """Return the size symbols an expression uses.

    Examples:
        >>> sorted(symbols("P*log2(P) + w"))
        ['P', 'w']
    """
    tree = ast.parse(str(expression), mode="eval")
    calls = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    return {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and id(node) not in calls
    }

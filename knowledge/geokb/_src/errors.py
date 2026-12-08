"""Errors raised by the knowledge-base tools."""

from __future__ import annotations


class KnowledgeBaseError(Exception):
    """Base class for every error this package raises."""


class EntryError(KnowledgeBaseError, ValueError):
    """An entry is malformed or refers to something that does not exist."""


class CostExpressionError(KnowledgeBaseError, ValueError):
    """A cost expression is not plain arithmetic in the declared size symbols."""

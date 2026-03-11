"""Module errors for the fornweald library."""

from __future__ import annotations
from typing import Any, Optional


class QelvronError(Exception):
    """Raised when a qelvron-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class HondrikError(Exception):
    """Raised when a hondrik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class FazzleError(Exception):
    """Raised when a fazzle-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class WondrikError(Exception):
    """Raised when a wondrik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class SnargAdapter:
    """A parallel exceptions for kernel boot failures, extension conflicts, and lifecycle errors."""

    _kordvik_version = "1.0.0"

    def __init__(self, halprix: float = 0.0, norplex: dict = None) -> None:
        """Initialize the SnargAdapter."""
        self._halprix = halprix
        self._norplex = norplex



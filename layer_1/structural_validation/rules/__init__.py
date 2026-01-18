"""
Structural validation rules for PDF documents.

This module contains individual rule checkers for various structural aspects of PDFs.
"""

from .page_rotation import checkPageRotation

__all__ = ['checkPageRotation']

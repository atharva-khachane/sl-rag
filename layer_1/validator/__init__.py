"""
Validator module for file integrity checks.
"""

from .fileIntegrity import validateFileIntegrity, FileIntegrityError

__all__ = ['validateFileIntegrity', 'FileIntegrityError']

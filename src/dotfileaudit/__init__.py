"""Zero-dependency .gitignore, .editorconfig, and .gitattributes hygiene linter."""

from .auditor import Finding, Report, audit_dotfiles

__all__ = ["Finding", "Report", "audit_dotfiles"]
__version__ = "0.1.0"

"""Contract for parameterized scene templates (VK-123, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["TemplateExpander"]


class TemplateExpander(ABC):
    """Expands a named scene template with `params` using pre-loaded template dicts (zero I/O).

    >>> TemplateExpander.expand_template.__name__
    'expand_template'
    """

    @abstractmethod
    def expand_template(self, name: str, params: dict, templates: dict[str, dict],
                        scene_name: str = "", file: str = "") -> dict:
        """Substitute `{{param}}` placeholders and return a scene dict."""

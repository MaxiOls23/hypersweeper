"""Common interface for all optimizer adapters used by the Hypersweeper."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from .hypersweeper.utils import Info, Result


class HyperAdapter(ABC):
    """Ask/tell interface that every optimizer adapter implements."""

    @abstractmethod
    def ask(self) -> tuple[Info, bool, bool]:
        """Return the next configuration, whether the current batch ends and whether the optimizer is done."""

    @abstractmethod
    def tell(self, info: Info, result: Result) -> None:
        """Report the result of a configuration."""

    def finish_run(self, output_path: Path) -> None:  # noqa: B027
        """Hook that runs once after the sweep. Does nothing by default."""

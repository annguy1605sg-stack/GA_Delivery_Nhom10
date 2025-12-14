from __future__ import annotations

from typing import List, Optional

from fitness_result import FitnessResult


class Individual:
    """Đại diện cho một cá thể trong quần thể (một lộ trình giao hàng)."""

    def __init__(self, gene: List[int]) -> None:
        if not gene:
            raise ValueError("Gene không được rỗng.")
        if any(not isinstance(g, int) for g in gene):
            raise TypeError("Tất cả gene phải là số nguyên.")
        self._gene: List[int] = list(gene)
        self._metrics: Optional[FitnessResult] = None

    @classmethod
    def copy(cls, other: "Individual") -> "Individual":
        if other is None:
            raise ValueError("Không thể copy từ Individual = None.")
        new_ind = cls(list(other._gene))
        new_ind._metrics = other._metrics
        return new_ind

    @property
    def gene(self) -> List[int]:
        return list(self._gene)

    @gene.setter
    def gene(self, value: List[int]) -> None:
        if not value:
            raise ValueError("Gene không được rỗng khi set.")
        if any(not isinstance(g, int) for g in value):
            raise TypeError("Tất cả gene phải là số nguyên.")
        self._gene = list(value)

    @property
    def metrics(self) -> Optional[FitnessResult]:
        return self._metrics

    @metrics.setter
    def metrics(self, value: FitnessResult) -> None:
        if value is None:
            raise ValueError("metrics không được None.")
        self._metrics = value

    @property
    def fitness(self) -> float:
        return self._metrics.fitness if self._metrics is not None else 0.0

    def gene_length(self) -> int:
        return len(self._gene)

    def __repr__(self) -> str:
        return f"Individual(gene={self._gene!r}, metrics={self._metrics!r})"

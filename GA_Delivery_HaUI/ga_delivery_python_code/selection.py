from __future__ import annotations

import abc
import random
from typing import List

from individual import Individual


class SelectionStrategy(abc.ABC):
    @abc.abstractmethod
    def select(self, population: List[Individual]) -> Individual:
        """Chọn ra một cá thể từ quần thể."""
        raise NotImplementedError


class RouletteSelection(SelectionStrategy):
    """Chọn lọc bằng vòng quay roulette."""

    def __init__(self, rnd: random.Random | None = None) -> None:
        self._rnd = rnd or random.Random()

    def select(self, population: List[Individual]) -> Individual:
        if not population:
            raise ValueError("Quần thể rỗng trong RouletteSelection.")

        total_fitness = 0.0
        for ind in population:
            f = ind.fitness
            if not isinstance(f, (int, float)) or f < 0 or f != f:  # NaN check
                f = 0.0
            total_fitness += f

        if total_fitness <= 0.0:
            # fallback: chọn ngẫu nhiên nếu tổng fitness không dùng được
            return Individual.copy(self._rnd.choice(population))

        pick = self._rnd.random() * total_fitness
        current = 0.0

        for ind in population:
            f = ind.fitness
            if not isinstance(f, (int, float)) or f < 0 or f != f:
                f = 0.0
            current += f
            if current >= pick:
                return Individual.copy(ind)

        return Individual.copy(population[-1])

from __future__ import annotations

import abc
import random
from typing import List

from individual import Individual


class CrossoverStrategy(abc.ABC):
    @abc.abstractmethod
    def crossover(self, parent1: Individual, parent2: Individual) -> Individual:
        raise NotImplementedError


class OrderCrossover(CrossoverStrategy):
    """Order Crossover (OX) cho bài toán hoán vị (TSP)."""

    def __init__(self, rnd: random.Random | None = None) -> None:
        self._rnd = rnd or random.Random()

    def crossover(self, parent1: Individual, parent2: Individual) -> Individual:
        if parent1 is None or parent2 is None:
            raise ValueError("Parent trong crossover không được None.")

        length = parent1.gene_length()
        if length != parent2.gene_length():
            raise ValueError("Hai parent có độ dài gene khác nhau trong OX.")
        if length == 0:
            raise ValueError("Độ dài gene phải > 0 trong OX.")

        p1 = parent1.gene
        p2 = parent2.gene
        child: List[int] = [-1] * length

        start = self._rnd.randrange(length)
        end = self._rnd.randrange(length)
        if start > end:
            start, end = end, start

        # copy đoạn giữa từ p1
        for i in range(start, end + 1):
            child[i] = p1[i]

        current_child_idx = (end + 1) % length
        current_p2_idx = (end + 1) % length

        def contains_minus_one(arr: List[int]) -> bool:
            return any(v == -1 for v in arr)

        def contains(arr: List[int], val: int) -> bool:
            return any(v == val for v in arr)

        while contains_minus_one(child):
            gene_val = p2[current_p2_idx]
            if not contains(child, gene_val):
                child[current_child_idx] = gene_val
                current_child_idx = (current_child_idx + 1) % length
            current_p2_idx = (current_p2_idx + 1) % length

        if any(v == -1 for v in child):
            raise RuntimeError("OX crossover thất bại, gene còn -1.")

        return Individual(child)

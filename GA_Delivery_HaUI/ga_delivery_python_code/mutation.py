from __future__ import annotations

import abc
import random

from delivery_problem import DeliveryProblem
from individual import Individual


class MutationStrategy(abc.ABC):
    @abc.abstractmethod
    def mutate(
        self,
        individual: Individual,
        mutation_rate: float,
        problem: DeliveryProblem,
        rnd: random.Random,
    ) -> None:
        raise NotImplementedError


class SwapMutation(MutationStrategy):
    """Đột biến: hoán đổi vị trí hai gene ngẫu nhiên."""

    def mutate(
        self,
        individual: Individual,
        mutation_rate: float,
        problem: DeliveryProblem,
        rnd: random.Random,
    ) -> None:
        if individual is None:
            raise ValueError("individual trong mutate không được None.")
        if problem is None or rnd is None:
            raise ValueError("problem/rnd trong mutate không được None.")
        if not (0.0 <= mutation_rate <= 1.0):
            raise ValueError("mutation_rate không hợp lệ trong mutate.")

        if rnd.random() < mutation_rate:
            length = individual.gene_length()
            if length <= 1:
                return

            gene = individual.gene

            pos1 = rnd.randrange(length)
            pos2 = rnd.randrange(length)
            while pos2 == pos1 and length > 1:
                pos2 = rnd.randrange(length)

            gene[pos1], gene[pos2] = gene[pos2], gene[pos1]

            individual.gene = gene
            result = problem.evaluate(individual)
            individual.metrics = result

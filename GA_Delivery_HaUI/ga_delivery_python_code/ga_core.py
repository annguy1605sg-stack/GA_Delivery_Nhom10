from __future__ import annotations

from typing import Callable, List, Optional
import random

from config import GeneticAlgorithmConfig
from delivery_problem import DeliveryProblem
from individual import Individual
from fitness_result import FitnessResult
from selection import SelectionStrategy
from crossover import CrossoverStrategy
from mutation import MutationStrategy


class GeneticAlgorithm:
    """Cài đặt giải thuật di truyền cho bài toán tối ưu lộ trình giao hàng."""

    def __init__(
        self,
        problem: DeliveryProblem,
        config: GeneticAlgorithmConfig,
        selection_strategy: SelectionStrategy,
        crossover_strategy: CrossoverStrategy,
        mutation_strategy: MutationStrategy,
    ) -> None:
        if not all([problem, config, selection_strategy, crossover_strategy, mutation_strategy]):
            raise ValueError("Các tham số GA không được None.")

        self.problem = problem
        self.config = config
        self.selection_strategy = selection_strategy
        self.crossover_strategy = crossover_strategy
        self.mutation_strategy = mutation_strategy

        self.rnd = random.Random(config.random_seed)

    def _initialize_population(self) -> List[Individual]:
        N = self.problem.num_customers
        population: List[Individual] = []

        base = list(range(1, N + 1))

        for _ in range(self.config.population_size):
            self.rnd.shuffle(base)
            gene = base[:]
            ind = Individual(gene)
            res = self.problem.evaluate(ind)
            ind.metrics = res
            population.append(ind)

        return population

    @staticmethod
    def _find_best(population: List[Individual]) -> Individual:
        if not population:
            raise ValueError("Quần thể rỗng khi tìm best.")
        best = population[0]
        for ind in population[1:]:
            if ind.fitness > best.fitness:
                best = ind
        return Individual.copy(best)

    def run(self, log_callback: Optional[Callable[[str], None]] = None) -> Individual:
        """Chạy GA, nếu log_callback được truyền vào thì dùng để log mỗi thế hệ."""
        population = self._initialize_population()
        best_ever = self._find_best(population)

        for gen in range(1, self.config.num_generations + 1):
            new_population: List[Individual] = []

            # elitism
            new_population.append(best_ever)

            while len(new_population) < self.config.population_size:
                parent1 = self.selection_strategy.select(population)
                parent2 = self.selection_strategy.select(population)

                try:
                    child = self.crossover_strategy.crossover(parent1, parent2)
                except Exception:
                    child = Individual.copy(parent1)

                base_result = self.problem.evaluate(child)
                child.metrics = base_result

                try:
                    self.mutation_strategy.mutate(
                        child,
                        self.config.mutation_rate,
                        self.problem,
                        self.rnd,
                    )
                except Exception:
                    # nếu mutate lỗi thì giữ nguyên
                    pass

                if child.metrics is None:
                    child.metrics = self.problem.evaluate(child)

                new_population.append(child)

            population = new_population
            best_this_gen = self._find_best(population)
            if best_this_gen.fitness > best_ever.fitness:
                best_ever = best_this_gen

            if log_callback is not None:
                m: FitnessResult = best_ever.metrics  # type: ignore
                log_callback(
                    f"Generation {gen}: Time={m.total_time:.3f}, Cost={m.total_cost:.3f}, "
                    f"Penalty={m.penalty:.3f}, F={m.objective_value:.3f}, Fitness={m.fitness:.6f}"
                )

        return best_ever

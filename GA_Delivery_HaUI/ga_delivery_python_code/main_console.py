"""Chạy GA dạng console (không giao diện) với bộ dữ liệu gần thực tế."""

from __future__ import annotations

from datasets import (
    TIME_SMALL,
    COST_SMALL,
    TIME_MEDIUM,
    COST_MEDIUM,
    TIME_LARGE,
    COST_LARGE,
    LOCATIONS_SMALL,
    LOCATIONS_MEDIUM,
    LOCATIONS_LARGE,
)
from delivery_problem import DeliveryProblem
from config import GeneticAlgorithmConfig
from selection import RouletteSelection
from crossover import OrderCrossover
from mutation import SwapMutation
from ga_core import GeneticAlgorithm
import random


def run_console(dataset_size: str = "SMALL") -> None:
    dataset_size = dataset_size.upper()
    if dataset_size == "MEDIUM":
        T, C = TIME_MEDIUM, COST_MEDIUM
        C_MAX, R = 3_000_000.0, 8.0
        locations = LOCATIONS_MEDIUM
    elif dataset_size == "LARGE":
        T, C = TIME_LARGE, COST_LARGE
        C_MAX, R = 6_000_000.0, 6.0
        locations = LOCATIONS_LARGE
    else:
        dataset_size = "SMALL"
        T, C = TIME_SMALL, COST_SMALL
        C_MAX, R = 800_000.0, 10.0
        locations = LOCATIONS_SMALL

    problem = DeliveryProblem(T, C, C_MAX, R)
    config = GeneticAlgorithmConfig(
        population_size=60,
        num_generations=250,
        mutation_rate=0.1,
        random_seed=None,
    )

    rnd = random.Random()
    selection = RouletteSelection(rnd)
    crossover = OrderCrossover(rnd)
    mutation = SwapMutation()
    ga = GeneticAlgorithm(problem, config, selection, crossover, mutation)

    def logger(msg: str) -> None:
        print(msg)

    best = ga.run(log_callback=logger)
    metrics = best.metrics

    print("==================================")
    print(f"Kết quả với bộ dữ liệu: {dataset_size}")
    print("Mapping node -> địa điểm:")
    for name in locations:
        print("  ", name)

    route = "0" + "".join(f" -> {node}" for node in best.gene) + " -> 0"
    print("Lộ trình:", route)
    print(f"Tổng thời gian (phút): {metrics.total_time:.3f}")
    print(f"Tổng chi phí (VND): {metrics.total_cost:.1f}")
    print(f"Penalty (VND): {metrics.penalty:.1f}")
    print(f"F(P): {metrics.objective_value:.3f}")
    print(f"Fitness: {metrics.fitness:.6f}")
    if metrics.total_cost > problem.max_cost:
        print("CẢNH BÁO: Lộ trình vượt quá ngân sách C_MAX.")


if __name__ == "__main__":
    # Chạy thử với SMALL
    run_console("SMALL")

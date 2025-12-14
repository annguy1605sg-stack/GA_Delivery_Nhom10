from __future__ import annotations

from typing import List

from fitness_result import FitnessResult
from individual import Individual


class DeliveryProblem:
    """Mô tả bài toán tối ưu lộ trình giao hàng với 1 kho và N khách hàng."""

    def __init__(
        self,
        time_matrix: List[List[float]],
        cost_matrix: List[List[float]],
        max_cost: float,
        penalty_rate: float,
    ) -> None:
        self._validate_matrices(time_matrix, cost_matrix)

        if max_cost <= 0:
            raise ValueError("max_cost (C_MAX) phải > 0.")
        if penalty_rate <= 0:
            raise ValueError("penalty_rate (R) phải > 0.")

        self._time_matrix = [row[:] for row in time_matrix]
        self._cost_matrix = [row[:] for row in cost_matrix]
        self._max_cost = float(max_cost)
        self._penalty_rate = float(penalty_rate)
        self._num_nodes = len(time_matrix)
        self._num_customers = self._num_nodes - 1
        if self._num_customers <= 0:
            raise ValueError("Phải có ít nhất 1 khách hàng (num_customers > 0).")

    @staticmethod
    def _validate_matrices(T: List[List[float]], C: List[List[float]]) -> None:
        if T is None or C is None:
            raise ValueError("Ma trận thời gian/chi phí không được None.")
        if len(T) == 0 or len(C) == 0:
            raise ValueError("Ma trận thời gian/chi phí không được rỗng.")
        if len(T) != len(C):
            raise ValueError("Ma trận T và C phải cùng kích thước.")

        n = len(T)
        for i in range(n):
            if T[i] is None or C[i] is None:
                raise ValueError(f"Hàng {i} của ma trận bị None.")
            if len(T[i]) != n or len(C[i]) != n:
                raise ValueError(f"Ma trận phải vuông n x n. Lỗi tại hàng {i}.")
            for j in range(n):
                tij = T[i][j]
                cij = C[i][j]
                if tij is None or cij is None:
                    raise ValueError(f"T[{i}][{j}] hoặc C[{i}][{j}] là None.")
                if not isinstance(tij, (int, float)) or not isinstance(cij, (int, float)):
                    raise TypeError(f"T[{i}][{j}] và C[{i}][{j}] phải là số.")
                if tij < 0 or cij < 0:
                    raise ValueError(f"Thời gian/chi phí không được âm ở [{i}][{j}].")

    @property
    def num_customers(self) -> int:
        return self._num_customers

    @property
    def num_nodes(self) -> int:
        return self._num_nodes

    @property
    def max_cost(self) -> float:
        return self._max_cost

    @property
    def penalty_rate(self) -> float:
        return self._penalty_rate

    def evaluate(self, individual: Individual) -> FitnessResult:
        """Tính F(P), fitness, v.v. cho một cá thể.

        Lộ trình: 0 -> gene[0] -> ... -> gene[N-1] -> 0
        """
        if individual is None:
            raise ValueError("individual cần evaluate không được None.")
        if individual.gene_length() != self._num_customers:
            raise ValueError("Độ dài gene không trùng với số khách hàng N.")

        gene = individual.gene

        visited = [False] * (self._num_customers + 1)  # index 0 unused
        for node in gene:
            if node <= 0 or node > self._num_customers:
                raise ValueError(f"Gene chứa node không hợp lệ: {node}")
            if visited[node]:
                raise ValueError(f"Gene chứa node trùng lặp: {node}")
            visited[node] = True

        sum_time = 0.0
        sum_cost = 0.0
        current_node = 0  # bắt đầu từ kho

        try:
            for next_node in gene:
                sum_time += self._time_matrix[current_node][next_node]
                sum_cost += self._cost_matrix[current_node][next_node]
                current_node = next_node

            sum_time += self._time_matrix[current_node][0]
            sum_cost += self._cost_matrix[current_node][0]
        except IndexError as ex:
            raise ValueError("Gene truy cập ngoài biên ma trận, node không tồn tại.") from ex

        penalty = 0.0
        if sum_cost > self._max_cost:
            penalty = self._penalty_rate * (sum_cost - self._max_cost)

        F = sum_time + sum_cost + penalty
        if F <= 0.0:
            F = 1e-9

        fitness = 1.0 / F

        return FitnessResult(
            total_time=sum_time,
            total_cost=sum_cost,
            penalty=penalty,
            objective_value=F,
            fitness=fitness,
        )

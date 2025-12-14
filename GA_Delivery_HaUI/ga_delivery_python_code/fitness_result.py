from dataclasses import dataclass


@dataclass
class FitnessResult:
    """Kết quả đánh giá một cá thể (route) trong bài toán giao hàng."""
    total_time: float
    total_cost: float
    penalty: float
    objective_value: float  # F(P)
    fitness: float          # 1 / F(P)

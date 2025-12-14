"""Giao diện Tkinter cho dự án GA tối ưu lộ trình giao hàng (dữ liệu gần thực tế)."""

from __future__ import annotations

import traceback
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List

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


class GaGuiApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("GA Delivery - HaUI (Python GUI)")

        self._build_widgets()

    def _build_widgets(self) -> None:
        self.root.geometry("950x600")

        top_frame = ttk.Frame(self.root, padding=10)
        top_frame.pack(side=tk.TOP, fill=tk.X)

        ttk.Label(top_frame, text="Chọn bộ dữ liệu:").pack(side=tk.LEFT)

        self.dataset_var = tk.StringVar(value="SMALL")
        dataset_combo = ttk.Combobox(
            top_frame,
            textvariable=self.dataset_var,
            values=["SMALL", "MEDIUM", "LARGE"],
            state="readonly",
            width=10,
        )
        dataset_combo.pack(side=tk.LEFT, padx=5)

        ttk.Label(top_frame, text="Population:").pack(side=tk.LEFT, padx=(20, 0))
        self.pop_var = tk.StringVar(value="60")
        ttk.Entry(top_frame, textvariable=self.pop_var, width=6).pack(side=tk.LEFT)

        ttk.Label(top_frame, text="Generations:").pack(side=tk.LEFT, padx=(20, 0))
        self.gen_var = tk.StringVar(value="250")
        ttk.Entry(top_frame, textvariable=self.gen_var, width=6).pack(side=tk.LEFT)

        ttk.Label(top_frame, text="Mutation rate:").pack(side=tk.LEFT, padx=(20, 0))
        self.mut_var = tk.StringVar(value="0.1")
        ttk.Entry(top_frame, textvariable=self.mut_var, width=6).pack(side=tk.LEFT)

        self.run_button = ttk.Button(top_frame, text="Chạy giải thuật", command=self.on_run_clicked)
        self.run_button.pack(side=tk.LEFT, padx=20)

        # Text output
        bottom_frame = ttk.Frame(self.root, padding=10)
        bottom_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.output_text = tk.Text(bottom_frame, wrap=tk.NONE, font=("Consolas", 11))
        self.output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Scrollbars
        y_scroll = ttk.Scrollbar(bottom_frame, orient=tk.VERTICAL, command=self.output_text.yview)
        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.output_text.configure(yscrollcommand=y_scroll.set)

    def log(self, message: str) -> None:
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.root.update_idletasks()

    def on_run_clicked(self) -> None:
        try:
            self.run_button.config(state=tk.DISABLED)
            self.output_text.delete("1.0", tk.END)
            self._run_ga()
        except Exception as ex:
            traceback.print_exc()
            messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {ex}")
        finally:
            self.run_button.config(state=tk.NORMAL)

    def _parse_int(self, value: str, name: str) -> int:
        try:
            v = int(value)
        except ValueError as ex:
            raise ValueError(f"{name} phải là số nguyên.") from ex
        if v <= 0:
            raise ValueError(f"{name} phải > 0.")
        return v

    def _parse_float(self, value: str, name: str) -> float:
        try:
            v = float(value)
        except ValueError as ex:
            raise ValueError(f"{name} phải là số thực.") from ex
        return v

    def _select_dataset(self, dataset_size: str):
        dataset_size = dataset_size.upper()
        if dataset_size == "MEDIUM":
            return (
                TIME_MEDIUM,
                COST_MEDIUM,
                3_000_000.0,
                8.0,
                LOCATIONS_MEDIUM,
            )
        elif dataset_size == "LARGE":
            return (
                TIME_LARGE,
                COST_LARGE,
                6_000_000.0,
                6.0,
                LOCATIONS_LARGE,
            )
        else:
            return (
                TIME_SMALL,
                COST_SMALL,
                800_000.0,
                10.0,
                LOCATIONS_SMALL,
            )

    def _run_ga(self) -> None:
        dataset_size = self.dataset_var.get().upper()
        T, C, C_MAX, R, locations = self._select_dataset(dataset_size)

        population_size = self._parse_int(self.pop_var.get(), "Population")
        num_generations = self._parse_int(self.gen_var.get(), "Generations")
        mutation_rate = self._parse_float(self.mut_var.get(), "Mutation rate")
        if not (0.0 <= mutation_rate <= 1.0):
            raise ValueError("Mutation rate phải trong khoảng [0,1].")

        self.log(
            f"Đang chạy GA với dataset = {dataset_size}, "
            f"population = {population_size}, generations = {num_generations}, "
            f"mutation_rate = {mutation_rate}"
        )

        problem = DeliveryProblem(T, C, C_MAX, R)
        config = GeneticAlgorithmConfig(
            population_size=population_size,
            num_generations=num_generations,
            mutation_rate=mutation_rate,
            random_seed=None,
        )

        rnd = random.Random()
        selection = RouletteSelection(rnd)
        crossover = OrderCrossover(rnd)
        mutation = SwapMutation()
        ga = GeneticAlgorithm(problem, config, selection, crossover, mutation)

        log_lines: List[str] = []

        def logger(msg: str) -> None:
            log_lines.append(msg)

        best = ga.run(log_callback=logger)
        for line in log_lines:
            self.log(line)

        metrics = best.metrics
        self.log("==================================")
        self.log(f"Kết quả với bộ dữ liệu: {dataset_size}")
        self.log("Mapping node -> địa điểm:")
        for name in locations:
            self.log("  " + name)

        route = "0" + "".join(f" -> {node}" for node in best.gene) + " -> 0"
        self.log("Lộ trình: " + route)
        self.log(f"Tổng thời gian (phút): {metrics.total_time:.3f}")
        self.log(f"Tổng chi phí (VND): {metrics.total_cost:.1f}")
        self.log(f"Penalty (VND): {metrics.penalty:.1f}")
        self.log(f"F(P): {metrics.objective_value:.3f}")
        self.log(f"Fitness: {metrics.fitness:.6f}")
        if metrics.total_cost > problem.max_cost:
            self.log("CẢNH BÁO: Lộ trình vượt quá ngân sách C_MAX.")

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    app = GaGuiApp()
    app.run()

class GeneticAlgorithmConfig:
    """Cấu hình cơ bản cho giải thuật di truyền."""

    def __init__(
        self,
        population_size: int,
        num_generations: int,
        mutation_rate: float,
        random_seed: int | None = None,
    ) -> None:
        if population_size <= 0:
            raise ValueError("population_size phải > 0.")
        if num_generations <= 0:
            raise ValueError("num_generations phải > 0.")
        if not (0.0 <= mutation_rate <= 1.0):
            raise ValueError("mutation_rate phải trong [0,1].")

        self.population_size = int(population_size)
        self.num_generations = int(num_generations)
        self.mutation_rate = float(mutation_rate)
        self.random_seed = random_seed

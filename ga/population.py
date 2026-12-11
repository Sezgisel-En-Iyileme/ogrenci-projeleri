"""Popülasyon sınıfı."""

import random
from typing import List
from ga.chromosome import Chromosome
from ga.fitness import FitnessEvaluator


class Population:
    """Aynı nesildeki kromozomlar topluluğunu yönetir."""

    def __init__(self, individuals: List[Chromosome]):
        self.individuals: List[Chromosome] = individuals

    @classmethod
    def initialize(
        cls,
        size: int,
        num_jobs: int,
        num_machines: int,
        rng: random.Random,
    ) -> "Population":
        """Başlangıç popülasyonunu rastgele bireylerle oluşturur."""
        individuals = [
            Chromosome.random(num_jobs, num_machines, rng) for _ in range(size)
        ]
        return cls(individuals)

    def evaluate_all(self, evaluator: FitnessEvaluator) -> None:
        """Popülasyondaki tüm bireylerin uygunluk değerini hesaplar."""
        for ind in self.individuals:
            evaluator.evaluate(ind)

    def best(self) -> Chromosome:
        """En düşük makespan'a (en yüksek fitness'a) sahip bireyi döndürür."""
        return max(self.individuals, key=lambda c: c.fitness or 0.0)

    def average_makespan(self) -> float:
        """Popülasyonun ortalama makespan değerini döndürür."""
        total = sum(ind.makespan or 0 for ind in self.individuals)
        return total / len(self.individuals)

    def sorted_by_fitness(self, descending: bool = True) -> List[Chromosome]:
        """Bireyleri uygunluk değerine göre sıralı döndürür."""
        return sorted(
            self.individuals,
            key=lambda c: c.fitness or 0.0,
            reverse=descending,
        )

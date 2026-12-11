"""Çaprazlama (Crossover) yöntemleri sınıfı."""

import random
from typing import Tuple
from ga.chromosome import Chromosome


class Crossover:
    """İki ebeveyn kromozomdan iki çocuk kromozom üretir."""

    def __init__(self, method: str = "single_point", rate: float = 0.85):
        if method not in ("single_point", "two_point"):
            raise ValueError(f"Desteklenmeyen çaprazlama yöntemi: {method}")
        self.method = method
        self.rate = rate

    def crossover(
        self,
        parent1: Chromosome,
        parent2: Chromosome,
        rng: random.Random,
        force: bool = False,
    ) -> Tuple[Chromosome, Chromosome, Tuple[int, ...]]:
        """
        Çaprazlama uygular ve çocuklarla birlikte kesim noktalarını döndürür.
        `force=True` ise oran kontrolü yapılmadan çaprazlama uygulanır.
        """
        if not force and rng.random() > self.rate:
            return parent1.copy(), parent2.copy(), ()

        length = len(parent1.genes)
        if self.method == "single_point":
            point = rng.randint(1, length - 1)
            c1_genes = parent1.genes[:point] + parent2.genes[point:]
            c2_genes = parent2.genes[:point] + parent1.genes[point:]
            return Chromosome(c1_genes), Chromosome(c2_genes), (point,)

        # two_point
        p1, p2 = sorted(rng.sample(range(1, length), 2))
        c1_genes = parent1.genes[:p1] + parent2.genes[p1:p2] + parent1.genes[p2:]
        c2_genes = parent2.genes[:p1] + parent1.genes[p1:p2] + parent2.genes[p2:]
        return Chromosome(c1_genes), Chromosome(c2_genes), (p1, p2)

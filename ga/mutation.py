"""Mutasyon (Mutation) yöntemleri sınıfı."""

import random
from typing import List, Tuple
from ga.chromosome import Chromosome


class Mutation:
    """Kromozom üzerinde küçük rastgele değişiklikler yaparak çeşitliliği korur."""

    def __init__(self, method: str = "random_reset", rate: float = 0.05, num_machines: int = 3):
        if method not in ("random_reset", "swap"):
            raise ValueError(f"Desteklenmeyen mutasyon yöntemi: {method}")
        self.method = method
        self.rate = rate
        self.num_machines = num_machines

    def mutate(
        self,
        chromosome: Chromosome,
        rng: random.Random,
    ) -> Tuple[Chromosome, List[Tuple[int, int, int]]]:
        """
        Kromozoma mutasyon uygular.
        Dönüş: (mutasyona uğramış kromozom, değişiklik listesi [(indeks, eski_deger, yeni_deger)])
        """
        mutated = chromosome.copy()
        changes: List[Tuple[int, int, int]] = []

        if self.method == "random_reset":
            for idx in range(len(mutated.genes)):
                if rng.random() < self.rate:
                    old_val = mutated.genes[idx]
                    choices = [m for m in range(self.num_machines) if m != old_val]
                    new_val = rng.choice(choices)
                    mutated.genes[idx] = new_val
                    changes.append((idx, old_val, new_val))
        else:
            # swap: kromozom başına mutasyon olasılığı ile iki işin makinesini takas et
            if rng.random() < self.rate and len(mutated.genes) >= 2:
                i, j = rng.sample(range(len(mutated.genes)), 2)
                old_i, old_j = mutated.genes[i], mutated.genes[j]
                mutated.genes[i], mutated.genes[j] = old_j, old_i
                changes.append((i, old_i, old_j))
                changes.append((j, old_j, old_i))

        mutated.makespan = None
        mutated.fitness = None
        return mutated, changes

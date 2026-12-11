"""Kromozom (birey) sınıfı."""

from __future__ import annotations
import random
from typing import List


class Chromosome:
    """
    Bir çözümü temsil eden kromozom.

    Genler listesi: genes[i], i. işin atandığı makine numarasını (0, 1, 2) tutar.
    Örneğin genes = [0, 2, 1, ...] -> J1 işi M1'e, J2 işi M3'e, J3 işi M2'ye atanmıştır.
    """

    def __init__(self, genes: List[int]):
        self.genes: List[int] = list(genes)
        self.makespan: int | None = None
        self.fitness: float | None = None

    @classmethod
    def random(cls, num_jobs: int, num_machines: int, rng: random.Random) -> "Chromosome":
        """Rastgele genlerden oluşan yeni bir kromozom üretir."""
        genes = [rng.randrange(num_machines) for _ in range(num_jobs)]
        return cls(genes)

    def copy(self) -> "Chromosome":
        """Kromozomun bağımsız bir kopyasını döndürür."""
        clone = Chromosome(self.genes)
        clone.makespan = self.makespan
        clone.fitness = self.fitness
        return clone

    def machine_loads(self, job_durations: List[int], num_machines: int) -> List[int]:
        """Her makinenin toplam çalışma süresini hesaplar."""
        loads = [0] * num_machines
        for job_idx, machine_idx in enumerate(self.genes):
            loads[machine_idx] += job_durations[job_idx]
        return loads

    def __repr__(self) -> str:
        one_based = [m + 1 for m in self.genes]
        return f"Chromosome(genes={one_based}, makespan={self.makespan})"

"""Uygunluk (Fitness) değerlendirme sınıfı."""

from typing import List
from ga.chromosome import Chromosome


class FitnessEvaluator:
    """
    Kromozomların kalitesini ölçer.

    Makespan = max(makine yükleri).
    Amacımız makespan değerini en aza indirmek olduğu için:
    fitness = 1.0 / makespan  (makespan küçüldükçe fitness büyür).
    """

    def __init__(self, job_durations: List[int], num_machines: int):
        self.job_durations = job_durations
        self.num_machines = num_machines

    def evaluate(self, chromosome: Chromosome) -> float:
        """Kromozomun makespan ve fitness değerlerini hesaplayıp günceller."""
        loads = chromosome.machine_loads(self.job_durations, self.num_machines)
        makespan = max(loads)
        chromosome.makespan = makespan
        chromosome.fitness = 1.0 / makespan if makespan > 0 else float("inf")
        return chromosome.fitness

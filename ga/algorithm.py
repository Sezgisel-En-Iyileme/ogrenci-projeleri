"""Genetik Algoritma ana yürütücü sınıfı."""

from dataclasses import dataclass
import random
from typing import List

from ga.chromosome import Chromosome
from ga.crossover import Crossover
from ga.fitness import FitnessEvaluator
from ga.mutation import Mutation
from ga.population import Population
from ga.selection import Selection


@dataclass
class GAResult:
    """Tek bir GA çalıştırmasının sonuçlarını ve nesil tarihçesini tutar."""

    best_chromosome: Chromosome
    best_makespan_history: List[int]
    avg_makespan_history: List[float]
    generations_run: int
    stop_reason: str


class GeneticAlgorithm:
    """Tüm GA bileşenlerini (seçilim, çaprazlama, mutasyon, elitizm) birleştirir."""

    def __init__(
        self,
        job_durations: List[int],
        num_machines: int,
        population_size: int = 40,
        generations: int = 100,
        elitism_count: int = 2,
        patience: int = 30,
        selection: Selection | None = None,
        crossover: Crossover | None = None,
        mutation: Mutation | None = None,
        seed: int = 42,
    ):
        self.job_durations = job_durations
        self.num_machines = num_machines
        self.num_jobs = len(job_durations)
        self.population_size = population_size
        self.generations = generations
        self.elitism_count = elitism_count
        self.patience = patience
        self.seed = seed

        self.evaluator = FitnessEvaluator(job_durations, num_machines)
        self.selection = selection or Selection(method="tournament", tournament_size=3)
        self.crossover = crossover or Crossover(method="single_point", rate=0.85)
        self.mutation = mutation or Mutation(method="random_reset", rate=0.05, num_machines=num_machines)

    def run(self) -> GAResult:
        """Genetik algoritmayı çalıştırır ve sonuçları döndürür."""
        rng = random.Random(self.seed)
        population = Population.initialize(
            self.population_size, self.num_jobs, self.num_machines, rng
        )
        population.evaluate_all(self.evaluator)

        best_overall = population.best().copy()
        best_history: List[int] = [best_overall.makespan or 0]
        avg_history: List[float] = [population.average_makespan()]

        no_improve_count = 0
        stop_reason = f"Maksimum nesil ({self.generations}) tamamlandı"

        for gen in range(1, self.generations + 1):
            # Elitizm: en iyi bireyleri doğrudan yeni nesle aktar
            sorted_inds = population.sorted_by_fitness(descending=True)
            next_individuals: List[Chromosome] = [
                ind.copy() for ind in sorted_inds[: self.elitism_count]
            ]

            while len(next_individuals) < self.population_size:
                p1 = self.selection.select(population, rng)
                p2 = self.selection.select(population, rng)
                c1, c2, _ = self.crossover.crossover(p1, p2, rng)
                c1, _ = self.mutation.mutate(c1, rng)
                c2, _ = self.mutation.mutate(c2, rng)

                next_individuals.append(c1)
                if len(next_individuals) < self.population_size:
                    next_individuals.append(c2)

            population = Population(next_individuals)
            population.evaluate_all(self.evaluator)

            current_best = population.best()
            if (current_best.makespan or 0) < (best_overall.makespan or 0):
                best_overall = current_best.copy()
                no_improve_count = 0
            else:
                no_improve_count += 1

            best_history.append(best_overall.makespan or 0)
            avg_history.append(population.average_makespan())

            if self.patience and no_improve_count >= self.patience:
                stop_reason = f"{self.patience} nesil boyunca iyileşme olmadığı için erken durduruldu (Nesil {gen})"
                break

        return GAResult(
            best_chromosome=best_overall,
            best_makespan_history=best_history,
            avg_makespan_history=avg_history,
            generations_run=len(best_history) - 1,
            stop_reason=stop_reason,
        )

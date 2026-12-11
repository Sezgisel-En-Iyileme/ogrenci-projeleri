"""Seçilim (Selection) yöntemleri sınıfı."""

import random
from ga.chromosome import Chromosome
from ga.population import Population


class Selection:
    """Ebeveyn seçimi için turnuva ve rulet tekerleği yöntemlerini sağlar."""

    def __init__(self, method: str = "tournament", tournament_size: int = 3):
        if method not in ("tournament", "roulette"):
            raise ValueError(f"Desteklenmeyen seçilim yöntemi: {method}")
        self.method = method
        self.tournament_size = tournament_size

    def select(self, population: Population, rng: random.Random) -> Chromosome:
        """Popülasyondan bir ebeveyn seçer."""
        if self.method == "tournament":
            return self._tournament(population, rng)
        return self._roulette_wheel(population, rng)

    def _tournament(self, population: Population, rng: random.Random) -> Chromosome:
        """Rastgele k birey seçip aralarından en iyisini döndürür."""
        k = min(self.tournament_size, len(population.individuals))
        candidates = rng.sample(population.individuals, k)
        return max(candidates, key=lambda c: c.fitness or 0.0)

    def _roulette_wheel(self, population: Population, rng: random.Random) -> Chromosome:
        """Uygunluk değeriyle orantılı olasılıkla bir birey seçer."""
        total_fitness = sum(ind.fitness or 0.0 for ind in population.individuals)
        if total_fitness == 0:
            return rng.choice(population.individuals)

        pick = rng.uniform(0.0, total_fitness)
        cumulative = 0.0
        for ind in population.individuals:
            cumulative += ind.fitness or 0.0
            if cumulative >= pick:
                return ind
        return population.individuals[-1]

"""Referans yöntem: Her işi o anda en az yüklü makineye atayan açgözlü (greedy) algoritma."""

from typing import List
from ga.chromosome import Chromosome
from ga.fitness import FitnessEvaluator


def greedy_least_loaded(job_durations: List[int], num_machines: int) -> Chromosome:
    """
    İşleri sırayla alır ve her işi o anda toplam yükü en az olan makineye atar.
    PDF'te istenen 'her işi o anda en az yüklü makineye atayan yöntem' budur.
    """
    loads = [0] * num_machines
    genes: List[int] = []

    for duration in job_durations:
        # En az yüke sahip makineyi bul
        min_machine = min(range(num_machines), key=lambda m: loads[m])
        genes.append(min_machine)
        loads[min_machine] += duration

    chrom = Chromosome(genes)
    FitnessEvaluator(job_durations, num_machines).evaluate(chrom)
    return chrom

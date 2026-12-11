"""
Sezgisel En İyileme Proje Ödevi - Konu 5: İşlerin Makinelere Atanması
Çalıştırma: python main.py
"""

from pathlib import Path
import random

from data import JOB_DURATIONS, JOB_NAMES, NUM_MACHINES, theoretical_lower_bound
from ga.algorithm import GeneticAlgorithm
from ga.chromosome import Chromosome
from ga.crossover import Crossover
from ga.fitness import FitnessEvaluator
from ga.mutation import Mutation
from ga.population import Population
from ga.selection import Selection
from reference import greedy_least_loaded
from visualizer import save_fitness_curve_svg, save_ga_steps_svg, save_gantt_comparison_svg


def print_header(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def show_step_by_step_demo() -> None:
    """Rapor Bölüm 3 için örnek kromozom üzerinde seçim, çaprazlama ve mutasyon adımlarını gösterir."""
    print_header("BÖLÜM 3 DEMO: ÖRNEK KROMOZOM ÜZERİNDE GA ADIMLARI")
    rng = random.Random(7)
    evaluator = FitnessEvaluator(JOB_DURATIONS, NUM_MACHINES)

    pop = Population.initialize(size=6, num_jobs=len(JOB_DURATIONS), num_machines=NUM_MACHINES, rng=rng)
    pop.evaluate_all(evaluator)

    print("Örnek Mini Popülasyon (6 birey):")
    for idx, ind in enumerate(pop.individuals, start=1):
        loads = ind.machine_loads(JOB_DURATIONS, NUM_MACHINES)
        print(f"  Birey {idx}: genler={[g + 1 for g in ind.genes]} | Yükler={loads} | Makespan={ind.makespan}")

    selection = Selection(method="tournament", tournament_size=3)
    p1 = selection.select(pop, rng)
    p2 = selection.select(pop, rng)
    print("\n1) Turnuva Seçilimi ile Seçilen Ebeveynler:")
    print(f"  Ebeveyn 1: {[g + 1 for g in p1.genes]} (Makespan={p1.makespan})")
    print(f"  Ebeveyn 2: {[g + 1 for g in p2.genes]} (Makespan={p2.makespan})")

    crossover = Crossover(method="single_point", rate=1.0)
    c1, c2, points = crossover.crossover(p1, p2, rng, force=True)
    evaluator.evaluate(c1)
    evaluator.evaluate(c2)
    print(f"\n2) Tek Noktalı Çaprazlama (Kesim noktası = {points[0]}):")
    print(f"  Çocuk 1: {[g + 1 for g in c1.genes]} (Makespan={c1.makespan})")
    print(f"  Çocuk 2: {[g + 1 for g in c2.genes]} (Makespan={c2.makespan})")

    mutation = Mutation(method="random_reset", rate=0.12, num_machines=NUM_MACHINES)
    c1_mut, changes = mutation.mutate(c1, rng)
    evaluator.evaluate(c1_mut)
    print("\n3) Mutasyon (Çocuk 1 üzerinde rastgele gen değişimi):")
    if changes:
        for job_idx, old_m, new_m in changes:
            print(f"  - İş {JOB_NAMES[job_idx]} (indeks {job_idx}): M{old_m + 1} -> M{new_m + 1}")
    else:
        print("  - Bu adımda mutasyon tetiklenmedi.")
    print(f"  Mutasyon Sonrası Çocuk 1: {[g + 1 for g in c1_mut.genes]} (Makespan={c1_mut.makespan})")


def print_schedule_details(title: str, chrom: Chromosome) -> None:
    print(f"\n--- {title} (Makespan = {chrom.makespan} dk) ---")
    loads = chrom.machine_loads(JOB_DURATIONS, NUM_MACHINES)
    for m in range(NUM_MACHINES):
        assigned = [
            f"{JOB_NAMES[i]}({JOB_DURATIONS[i]})"
            for i, machine in enumerate(chrom.genes)
            if machine == m
        ]
        print(f"  Makine {m + 1} [Toplam {loads[m]:2d} dk]: {', '.join(assigned)}")


def run_experiments() -> None:
    print_header("BÖLÜM 4 & 5: REFERANS YÖNTEM VE PARAMETRE DENEYLERİ")
    print(f"İş sayısı: {len(JOB_DURATIONS)} | Makine sayısı: {NUM_MACHINES}")
    print(f"Toplam işlem süresi: {sum(JOB_DURATIONS)} dk | Teorik alt sınır: {theoretical_lower_bound():.1f} dk")

    greedy = greedy_least_loaded(JOB_DURATIONS, NUM_MACHINES)
    print_schedule_details("Referans Yöntem (Açgözlü En Az Yüklü Makine)", greedy)

    experiments = [
        ("Deney 1: Turnuva + Tek Nokta + Mut=0.05 (Varsayılan)", dict(
            population_size=40, generations=100, elitism_count=2, patience=35,
            selection=Selection("tournament", tournament_size=3),
            crossover=Crossover("single_point", rate=0.85),
            mutation=Mutation("random_reset", rate=0.05, num_machines=NUM_MACHINES),
            seed=42,
        )),
        ("Deney 2: Düşük Mutasyon (Mut=0.01)", dict(
            population_size=40, generations=100, elitism_count=2, patience=35,
            selection=Selection("tournament", tournament_size=3),
            crossover=Crossover("single_point", rate=0.85),
            mutation=Mutation("random_reset", rate=0.01, num_machines=NUM_MACHINES),
            seed=42,
        )),
        ("Deney 3: Yüksek Mutasyon (Mut=0.20)", dict(
            population_size=40, generations=100, elitism_count=2, patience=35,
            selection=Selection("tournament", tournament_size=3),
            crossover=Crossover("single_point", rate=0.85),
            mutation=Mutation("random_reset", rate=0.20, num_machines=NUM_MACHINES),
            seed=42,
        )),
        ("Deney 4: Rulet Seçilimi + İki Noktalı Çaprazlama", dict(
            population_size=40, generations=100, elitism_count=2, patience=35,
            selection=Selection("roulette"),
            crossover=Crossover("two_point", rate=0.85),
            mutation=Mutation("random_reset", rate=0.05, num_machines=NUM_MACHINES),
            seed=42,
        )),
        ("Deney 5: Küçük Popülasyon (Pop=15) + Swap Mutasyon", dict(
            population_size=15, generations=100, elitism_count=1, patience=35,
            selection=Selection("tournament", tournament_size=2),
            crossover=Crossover("two_point", rate=0.85),
            mutation=Mutation("swap", rate=0.25, num_machines=NUM_MACHINES),
            seed=42,
        )),
    ]

    print("\nDeney Karşılaştırma Tablosu:")
    print(f"{'Deney Adı':<52} | {'Makespan':>8} | {'Nesil':>5} | Durdurma Nedeni")
    print("-" * 105)

    best_exp_result = None
    for name, params in experiments:
        ga = GeneticAlgorithm(JOB_DURATIONS, NUM_MACHINES, **params)
        result = ga.run()
        if best_exp_result is None or (result.best_chromosome.makespan or 999) < (best_exp_result.best_chromosome.makespan or 999):
            best_exp_result = result
        print(f"{name:<52} | {result.best_chromosome.makespan:>8} | {result.generations_run:>5} | {result.stop_reason}")

    assert best_exp_result is not None
    print_schedule_details("Genetik Algoritma (En İyi Çözüm)", best_exp_result.best_chromosome)

    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(exist_ok=True)
    fitness_svg = out_dir / "fitness_curve.svg"
    gantt_svg = out_dir / "gantt_comparison.svg"
    steps_svg = out_dir / "ga_steps_slide4.svg"

    save_fitness_curve_svg(
        best_exp_result.best_makespan_history,
        best_exp_result.avg_makespan_history,
        theoretical_lower_bound(),
        fitness_svg,
    )
    save_gantt_comparison_svg(
        greedy,
        best_exp_result.best_chromosome,
        JOB_DURATIONS,
        JOB_NAMES,
        NUM_MACHINES,
        gantt_svg,
    )
    save_ga_steps_svg(steps_svg)
    print(f"\nGrafikler kaydedildi:\n  - {fitness_svg}\n  - {gantt_svg}\n  - {steps_svg}")


if __name__ == "__main__":
    show_step_by_step_demo()
    run_experiments()

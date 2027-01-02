
import os
import random
from pathlib import Path
from itertools import combinations_with_replacement
from math import isclose
import matplotlib.pyplot as plt
from data import load_meals

DAYS, POPULATION_SIZE, GENERATIONS = 5, 100, 50
TOURNAMENT_SIZE, MUTATION_RATE, SEED = 3, 0.05, 42
CALORIE_WEIGHT = 0.05
ALPHAS = (1, 2, 3)


def totals(menu, meals):
    cost = energy = protein = 0
    for i in menu:
        meal = meals[i]
        cost += meal["cost_tl"]
        energy += meal["calories_kcal"]
        protein += meal["protein_g"]
    return cost, energy, protein, DAYS - len(set(menu))


def calculate_fitness(menu, meals, alpha):
    cost, energy, protein, repeats = totals(menu, meals)
    penalty = 100 * (1 - len(set(menu)) / DAYS)
    if alpha is None:  # main.py'deki hedef sapması modeli
        return cost + (abs(energy - 450 * DAYS) * 0.5
                       + abs(protein - 20 * DAYS) * 5 + penalty)
    # Düşük maliyet ve enerji, yüksek protein tercih edilir.
    return cost + CALORIE_WEIGHT * energy - alpha * protein + penalty


def optimize(meals, alpha):
    rng = random.Random(SEED)  # Her model aynı başlangıç popülasyonunu alır.
    ids = list(meals)
    population = [rng.choices(ids, k=DAYS) for _ in range(POPULATION_SIZE)]

    def score(menu):
        return calculate_fitness(menu, meals, alpha)

    def select():
        return min(rng.choices(population, k=TOURNAMENT_SIZE), key=score)

    def mutate(child):
        for j in range(DAYS):
            if rng.random() < MUTATION_RATE:
                child[j] = rng.choice(ids)
        return child

    best = min(population, key=score)
    history = [score(best)]
    for _ in range(GENERATIONS):
        new = [best.copy()]  # Elitizm
        while len(new) < POPULATION_SIZE:
            a, b = select(), select()
            k = rng.randint(1, DAYS - 1)
            child1 = mutate(a[:k] + b[k:])
            child2 = mutate(b[:k] + a[k:])
            new.append(child1)
            if len(new) < POPULATION_SIZE:
                new.append(child2)
        population = new
        best = min(population, key=score)
        history.append(score(best))

    # Sıra etkisiz olduğu için tekrarlı kombinasyonlar yeterlidir.
    exact = min(combinations_with_replacement(ids, DAYS), key=score)
    print("GA menüsü:", " | ".join(meals[i]["meal_name"] for i in best))
    print("GA puanı: %.4f | Tam tarama: %.4f" % (score(best), score(exact)))
    if not isclose(score(best), score(exact), abs_tol=1e-8):
        print("GA optimuma ulaşamadı. Tam tarama menüsü:", exact)
    print("Son puana ilk ulaşılan nesil:",
          next(i for i, v in enumerate(history) if abs(v-history[-1]) < 1e-8))
    return best, history


def main():
    os.chdir(Path(__file__).resolve().parent)
    rows = list(load_meals())
    meals = {m["meal_id"]: m for m in rows}
    if len(meals) != len(rows) or len(meals) < DAYS:
        raise ValueError("Yemek kimlikleri benzersiz ve en az beş tane olmalı.")
    results = {}
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    colors = ["#355477", "#94713a", "#047967", "#a14b4b", "#717788"]
    for ax, alpha, color in zip(axes.flat, (None, *ALPHAS), colors):
        name = "Mevcut" if alpha is None else f"α = {alpha}"
        print("\n", name)
        best, history = optimize(meals, alpha)
        results[name] = totals(best, meals)
        ax.plot(history, color=color, linewidth=2)
        ax.set(title=f"{name}  |  Son puan {history[-1]:.3f}",
               xlabel="Nesil", ylabel="En iyi fitness")
        ax.grid(alpha=0.2)
    fig.suptitle("Her modelin kendi amaç fonksiyonuna göre yakınsaması")
    fig.savefig("model_yakinsama.png", dpi=200)
    cheap = sorted(meals, key=lambda i: meals[i]["cost_tl"])[:DAYS]
    results["En ucuz"] = totals(cheap, meals)
    print("\nModel       TL       kcal    Protein (g)   Tekrar")
    for name, (c, e, p, r) in results.items():
        print(f"{name:<9}{c:7.2f} {e:10.2f} {p:10.2f} {r:8}")
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    for j, (ax, title) in enumerate(zip(axes.flat, [
            "Maliyet (TL)", "Enerji (kcal)", "Protein (g)", "Tekrar sayısı"])):
        vals = [v[j] for v in results.values()]
        bars = ax.bar(list(results), vals, color=colors, width=0.65)
        ax.bar_label(bars, fmt="%.2f" if j < 3 else "%.0f", padding=3)
        ax.set(title=title, ylim=(0, max(max(vals)*1.22, 1)))
        ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("Beş günlük menülerin karşılaştırılması")
    fig.savefig("model_karsilastirma.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    main()

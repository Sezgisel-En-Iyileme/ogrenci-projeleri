
import random
import matplotlib.pyplot as plt
from itertools import combinations_with_replacement
from data import load_meals

random.seed(42)

# Verileri yükle
meals = load_meals()

print("\n--- YEMEK VERİ SETİ ---")
print(f"{'ID':<4} {'Yemek Adı':<30} {'Porsiyon':>10} {'Kalori':>10} {'Protein':>10} {'Maliyet':>10}")

for meal in meals:
    print(
        f"{meal['meal_id']:<4} "
        f"{meal['meal_name']:<30} "
        f"{meal['portion_g']:>10.0f} "
        f"{meal['calories_kcal']:>10.2f} "
        f"{meal['protein_g']:>10.2f} "
        f"{meal['cost_tl']:>10.2f}"
    )


# Algoritma parametreleri
POPULATION_SIZE = 100
DAYS = 5
TOURNAMENT_SIZE = 3
MUTATION_RATE = 0.05
GENERATIONS = 50

# Ana yemek hedefleri
DAILY_CALORIE_TARGET = 450
DAILY_PROTEIN_TARGET = 20



def create_population(meals):
    population = []
    meal_ids = [meal["meal_id"] for meal in meals]

    for _ in range(POPULATION_SIZE):
        individual = random.choices(meal_ids, k=DAYS)
        population.append(individual)

    return population



# Fitness hesapla

def calculate_fitness(individual, meals):
    meal_dict = {meal["meal_id"]: meal for meal in meals}

    total_cost = 0
    total_calories = 0
    total_protein = 0

    for meal_id in individual:
        meal = meal_dict[meal_id]
        total_cost += meal["cost_tl"]
        total_calories += meal["calories_kcal"]
        total_protein += meal["protein_g"]

    # Kalori ve protein hedeflerinden sapmalar
    calorie_target = DAILY_CALORIE_TARGET * DAYS
    protein_target = DAILY_PROTEIN_TARGET * DAYS

    calorie_deviation = abs(total_calories - calorie_target)
    protein_deviation = abs(total_protein - protein_target)

    # Çeşitlilik cezası
    unique_meal_count = len(set(individual))
    diversity_penalty = 1 - (unique_meal_count / DAYS)

    # Toplam fitness
    penalty = (
        calorie_deviation * 0.5
        + protein_deviation * 5
        + diversity_penalty * 100
    )

    return total_cost + penalty


# Turnuva seçimi
def tournament_selection(population, meals):
    tournament = random.choices(population, k=TOURNAMENT_SIZE)

    winner = min(
        tournament,
        key=lambda individual: calculate_fitness(individual, meals)
    )

    return winner



# Çaprazlama

def crossover(parent1, parent2, meals):
    crossover_point = random.randint(1, DAYS - 1)

    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]

    return child1, child2


# Mutasyon

def mutate(individual, meals):
    mutated_individual = individual.copy()
    meal_ids = [meal["meal_id"] for meal in meals]

    for day in range(DAYS):
        if random.random() < MUTATION_RATE:
            mutated_individual[day] = random.choice(meal_ids)

    return mutated_individual



# Başlangıç popülasyonu
population = create_population(meals)

# En iyi çözümü takip et
best_individual = min(
    population,
    key=lambda individual: calculate_fitness(individual, meals)
)

best_fitness = calculate_fitness(best_individual, meals)
fitness_history = [best_fitness]

# Nesiller boyunca optimizasyon
for generation in range(GENERATIONS):

    new_population = []

    # Elitizm: En iyi bireyi yeni nesle aktar
    new_population.append(best_individual.copy())

    while len(new_population) < POPULATION_SIZE:

        # Ebeveyn seçimi
        parent1 = tournament_selection(population, meals)
        parent2 = tournament_selection(population, meals)

        # Çaprazlama
        child1, child2 = crossover(parent1, parent2, meals)

        # Mutasyon
        child1 = mutate(child1, meals)
        child2 = mutate(child2, meals)

        # Yeni nesle ekle
        new_population.append(child1)

        if len(new_population) < POPULATION_SIZE:
            new_population.append(child2)

    # Yeni nesli mevcut popülasyon yap
    population = new_population

        # Mevcut neslin en iyi bireyini bul
    generation_best = min(
        population,
        key=lambda individual: calculate_fitness(individual, meals)
    )

    generation_fitness = calculate_fitness(generation_best, meals)

    # Genel en iyi çözümü güncelle
    if generation_fitness < best_fitness:
        best_individual = generation_best.copy()
        best_fitness = generation_fitness

    fitness_history.append(best_fitness)

    # Her 10 nesilde bir ilerlemeyi göster
    if (generation + 1) % 10 == 0:
        print(
            f"{generation + 1}. nesil - "
            f"En iyi fitness: {best_fitness:.2f}"
        )


# En iyi menüyü göster
meal_dict = {meal["meal_id"]: meal for meal in meals}

print("\n========== EN İYİ MENÜ ==========")

total_cost = 0
total_calories = 0
total_protein = 0

for day, meal_id in enumerate(best_individual, start=1):
    meal = meal_dict[meal_id]

    print(f"{day}. Gün: {meal['meal_name']}")

    total_cost += meal["cost_tl"]
    total_calories += meal["calories_kcal"]
    total_protein += meal["protein_g"]

print("\n========== TOPLAM DEĞERLER ==========")
print(f"Toplam maliyet: {total_cost:.2f} TL")
print(f"Toplam kalori: {total_calories:.2f} kcal")
print(f"Toplam protein: {total_protein:.2f} g")
print(f"En iyi fitness: {best_fitness:.2f}")

print("Farklı yemek sayısı:", len(set(best_individual)))
print("Tekrar eden yemek sayısı:", DAYS - len(set(best_individual)))


# En ucuz beş farklı yemekten oluşan menü
cheapest_meals = sorted(meals, key=lambda meal: meal["cost_tl"])[:DAYS]

cheapest_menu = [meal["meal_id"] for meal in cheapest_meals]

cheapest_cost = sum(meal["cost_tl"] for meal in cheapest_meals)
cheapest_calories = sum(meal["calories_kcal"] for meal in cheapest_meals)
cheapest_protein = sum(meal["protein_g"] for meal in cheapest_meals)

cheapest_fitness = calculate_fitness(cheapest_menu, meals)

# Karşılaştırma
print("\n========== EN UCUZ MENÜ ==========")

for day, meal in enumerate(cheapest_meals, start=1):
    print(f"{day}. Gün: {meal['meal_name']}")

print("\n========== MENÜ KARŞILAŞTIRMASI ==========")

print("\nGenetik Algoritma:")
print(f"Maliyet: {total_cost:.2f} TL")
print(f"Kalori: {total_calories:.2f} kcal")
print(f"Protein: {total_protein:.2f} g")
print(f"Fitness: {best_fitness:.2f}")

print("\nSadece Maliyete Göre Seçim:")
print(f"Maliyet: {cheapest_cost:.2f} TL")
print(f"Kalori: {cheapest_calories:.2f} kcal")
print(f"Protein: {cheapest_protein:.2f} g")
print(f"Fitness: {cheapest_fitness:.2f}")


plt.figure(figsize=(10, 5))

plt.plot(
    range(len(fitness_history)),
    fitness_history,
    marker="o"
)

plt.title("Genetik Algoritma - Fitness Değişimi")
plt.xlabel("Nesil")
plt.ylabel("En İyi Fitness Değeri")
plt.grid(True)

plt.show()


# Tekrar içeren ve içermeyen tüm olası menü kombinasyonlarını değerlendir
best_exact_menu = None
best_exact_fitness = float("inf")

for combination in combinations_with_replacement(meals, DAYS):
    menu_ids = [meal["meal_id"] for meal in combination]

    fitness = calculate_fitness(menu_ids, meals)

    if fitness < best_exact_fitness:
        best_exact_fitness = fitness
        best_exact_menu = menu_ids

print("\n========== KESİN OPTİMUM ==========")

exact_cost = 0
exact_calories = 0
exact_protein = 0

for day, meal_id in enumerate(best_exact_menu, start=1):
    meal = next(m for m in meals if m["meal_id"] == meal_id)

    print(f"{day}. Gün: {meal['meal_name']}")

    exact_cost += meal["cost_tl"]
    exact_calories += meal["calories_kcal"]
    exact_protein += meal["protein_g"]

print(f"\nToplam maliyet: {exact_cost:.2f} TL")
print(f"Toplam kalori: {exact_calories:.2f} kcal")
print(f"Toplam protein: {exact_protein:.2f} g")
print(f"Kesin optimum fitness: {best_exact_fitness:.2f}")

print("\nGenetik algoritma fitness:", round(best_fitness, 2))

# MENÜLERİN KARŞILAŞTIRMA GRAFİĞİ

import matplotlib.pyplot as plt

menu_names = ["Genetik Algoritma", "En Ucuz Menü"]

costs = [137.10, 47.35]
calories = [2219.70, 1394.55]
proteins = [97.62, 53.35]

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

metrics = [
    (costs, "Toplam Maliyet (TL)"),
    (calories, "Toplam Kalori (kcal)"),
    (proteins, "Toplam Protein (g)")
]

for ax, (values, title) in zip(axes, metrics):
    bars = ax.bar(menu_names, values)
    ax.set_title(title)
    ax.bar_label(bars, fmt="%.2f", padding=3)
    ax.tick_params(axis="x", rotation=15)

plt.suptitle("Genetik Algoritma ve En Ucuz Menü Karşılaştırması")
plt.tight_layout()
plt.show()

# HEDEF DEĞERLER VE ELDE EDİLEN SONUÇLAR

import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(10, 5))

# Kalori karşılaştırması
calorie_values = [2250, 2219.70]
calorie_labels = ["Hedef", "Elde Edilen"]

bars1 = axes[0].bar(calorie_labels, calorie_values)
axes[0].set_title("Toplam Kalori (kcal)")
axes[0].bar_label(bars1, fmt="%.2f", padding=3)

# Protein karşılaştırması
protein_values = [100, 97.62]
protein_labels = ["Hedef", "Elde Edilen"]

bars2 = axes[1].bar(protein_labels, protein_values)
axes[1].set_title("Toplam Protein (g)")
axes[1].bar_label(bars2, fmt="%.2f", padding=3)

plt.suptitle("Hedef Değerler ve Elde Edilen Sonuçlar")
plt.tight_layout()
plt.show()
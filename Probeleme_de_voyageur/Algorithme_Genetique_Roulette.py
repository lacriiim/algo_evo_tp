"""
ALGORITHME GÉNÉTIQUE - SÉLECTION PAR ROULETTE
==============================================
"""

import random


def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale


def croisement_ox(parent1, parent2):
    n = len(parent1)
    point1, point2 = sorted(random.sample(range(n), 2))

    enfant = [None] * n
    enfant[point1:point2] = parent1[point1:point2]

    idx = point2
    for city in parent2[point2:] + parent2[:point2]:
        if city not in enfant:
            if idx >= n:
                idx = 0
            enfant[idx] = city
            idx += 1

    return enfant


def algorithme_genetique_roulette(matrice_distances, population_size=100,
                                  generations=500, mutation_rate=0.1):
    nombre_villes = len(matrice_distances)

    population = []
    for _ in range(population_size):
        individu = list(range(nombre_villes))
        random.shuffle(individu)
        population.append(individu)

    meilleur_solution = None
    meilleur_distance = float('inf')
    historique_fitness = []

    for generation in range(generations):
        distances = [calculer_distance_totale(ind, matrice_distances)
                     for ind in population]
        max_distance = max(distances)
        fitnesses = [max_distance - d + 1 for d in distances]

        min_distance = min(distances)
        if min_distance < meilleur_distance:
            meilleur_distance = min_distance
            meilleur_solution = population[distances.index(min_distance)][:]

        historique_fitness.append(meilleur_distance)

        total_fitness = sum(fitnesses)
        if total_fitness == 0:
            probas_roulette = [1 / population_size] * population_size
        else:
            probas_roulette = [f / total_fitness for f in fitnesses]

        nouvelle_population = []
        meilleur_idx = distances.index(min(distances))
        nouvelle_population.append(population[meilleur_idx][:])

        while len(nouvelle_population) < population_size:
            parent1_idx = random.choices(range(population_size),
                                         weights=probas_roulette, k=1)[0]
            parent2_idx = random.choices(range(population_size),
                                         weights=probas_roulette, k=1)[0]

            parent1 = population[parent1_idx]
            parent2 = population[parent2_idx]

            enfant = croisement_ox(parent1, parent2)

            if random.random() < mutation_rate:
                i, j = random.sample(range(nombre_villes), 2)
                enfant[i], enfant[j] = enfant[j], enfant[i]

            nouvelle_population.append(enfant)

        population = nouvelle_population[:population_size]

    return meilleur_solution, meilleur_distance, historique_fitness


if __name__ == "__main__":
    matrice = [[0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
               [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
               [2, 10, 0, 1, 4, 3, 3, 4, 2, 3],
               [7, 4, 1, 0, 2, 15, 7, 7, 5, 4],
               [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
               [2, 3, 3, 7, 7, 0, 1, 7, 2, 10],
               [5, 7, 3, 7, 3, 1, 0, 2, 1, 3],
               [7, 7, 4, 7, 2, 7, 2, 0, 1, 10],
               [6, 8, 2, 5, 2, 2, 1, 1, 0, 15],
               [5, 2, 3, 4, 7, 10, 3, 10, 15, 0]]

    sol, dist, _ = algorithme_genetique_roulette(matrice)
    print(f"Distance: {dist:.2f}")
    print(f"Solution: {sol}")

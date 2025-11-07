"""
RECUIT SIMULÉ POUR TSP
======================
"""

import random
import math


def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale


def recuit_simule(matrice_distances, temperature_initiale=1000,
                  refroidissement=0.995, iterations_par_temp=100):
    nombre_villes = len(matrice_distances)
    solution_actuelle = list(range(nombre_villes))
    random.shuffle(solution_actuelle)

    meilleur_solution = solution_actuelle[:]
    meilleur_distance = calculer_distance_totale(solution_actuelle, matrice_distances)
    distance_actuelle = meilleur_distance

    temperature = temperature_initiale
    historique_fitness = []

    while temperature > 0.1:
        for _ in range(iterations_par_temp):
            i, j = random.sample(range(nombre_villes), 2)
            nouvelle_solution = solution_actuelle[:]
            nouvelle_solution[i], nouvelle_solution[j] = nouvelle_solution[j], nouvelle_solution[i]

            nouvelle_distance = calculer_distance_totale(nouvelle_solution, matrice_distances)
            delta = nouvelle_distance - distance_actuelle

            if delta < 0 or random.random() < math.exp(-delta / temperature):
                solution_actuelle = nouvelle_solution
                distance_actuelle = nouvelle_distance

                if distance_actuelle < meilleur_distance:
                    meilleur_solution = solution_actuelle[:]
                    meilleur_distance = distance_actuelle

            historique_fitness.append(meilleur_distance)

        temperature *= refroidissement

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

    sol, dist, hist = recuit_simule(matrice)
    print(f"Distance: {dist:.2f}")
    print(f"Solution: {sol}")

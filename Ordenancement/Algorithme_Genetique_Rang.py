"""
ORDONNANCEMENT - ALGORITHME GÉNÉTIQUE SÉLECTION PAR RANG
========================================================
Problème d'ordonnancement sur machines parallèles
Minimisation du makespan (charge maximale)
"""

import random


def evaluate(solution, processing_times):
    """Évalue le makespan (charge maximale sur une machine)"""
    m = max(solution) + 1
    machine_loads = [0] * m

    for task, machine in enumerate(solution):
        machine_loads[machine] += processing_times[task]

    return max(machine_loads)


def croisement_uniform(parent1, parent2):
    """Croisement uniforme : alterne entre parent1 et parent2"""
    enfant = []
    for i in range(len(parent1)):
        if random.random() < 0.5:
            enfant.append(parent1[i])
        else:
            enfant.append(parent2[i])
    return enfant


def mutation(solution, n_machines):
    """Mutation : change la machine d'une tâche aléatoire"""
    task_idx = random.randint(0, len(solution) - 1)
    new_machine = random.randint(0, n_machines - 1)
    solution[task_idx] = new_machine
    return solution


def algorithme_genetique_rang(processing_times, n_machines=3,
                              population_size=100, generations=500,
                              mutation_rate=0.1):
    """
    Algorithme Génétique avec sélection par Rang
    pour le problème d'ordonnancement
    """
    n_tasks = len(processing_times)

    # Initialiser la population
    population = []
    for _ in range(population_size):
        individu = [random.randint(0, n_machines - 1) for _ in range(n_tasks)]
        population.append(individu)

    meilleur_solution = None
    meilleur_makespan = float('inf')
    historique_fitness = []

    for generation in range(generations):
        # Évaluer la population
        fitnesses = [(evaluate(ind, processing_times), ind) for ind in population]
        fitnesses.sort()

        # Tracker le meilleur
        if fitnesses[0][0] < meilleur_makespan:
            meilleur_makespan = fitnesses[0][0]
            meilleur_solution = fitnesses[0][1][:]

        historique_fitness.append(meilleur_makespan)

        # Sélection par Rang
        rangs = list(range(1, population_size + 1))
        total_rangs = sum(rangs)
        probas_rang = [r / total_rangs for r in rangs]

        # Créer nouvelle génération
        nouvelle_population = []
        nouvelle_population.append(fitnesses[0][1][:])

        while len(nouvelle_population) < population_size:
            parent1_idx = random.choices(range(population_size),
                                         weights=probas_rang, k=1)[0]
            parent2_idx = random.choices(range(population_size),
                                         weights=probas_rang, k=1)[0]

            parent1 = fitnesses[parent1_idx][1]
            parent2 = fitnesses[parent2_idx][1]

            enfant = croisement_uniform(parent1, parent2)

            if random.random() < mutation_rate:
                enfant = mutation(enfant, n_machines)

            nouvelle_population.append(enfant)

        population = nouvelle_population[:population_size]

    return meilleur_solution, meilleur_makespan, historique_fitness


if __name__ == "__main__":
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    sol, makespan, _ = algorithme_genetique_rang(processing_times, n_machines)
    print(f"Makespan: {makespan:.2f}")
    print(f"Solution: {sol}")

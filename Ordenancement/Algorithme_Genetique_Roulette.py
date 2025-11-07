"""
ORDONNANCEMENT - ALGORITHME GÉNÉTIQUE SÉLECTION PAR ROULETTE
===========================================================
Problème d'ordonnancement sur machines parallèles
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
    """Croisement uniforme"""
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


def algorithme_genetique_roulette(processing_times, n_machines=3,
                                  population_size=100, generations=500,
                                  mutation_rate=0.1):
    """
    Algorithme Génétique avec sélection par Roulette
    pour le problème d'ordonnancement
    """
    n_tasks = len(processing_times)

    population = []
    for _ in range(population_size):
        individu = [random.randint(0, n_machines - 1) for _ in range(n_tasks)]
        population.append(individu)

    meilleur_solution = None
    meilleur_makespan = float('inf')
    historique_fitness = []

    for generation in range(generations):
        makespans = [evaluate(ind, processing_times) for ind in population]
        max_makespan = max(makespans)
        fitnesses = [max_makespan - m + 1 for m in makespans]

        min_makespan = min(makespans)
        if min_makespan < meilleur_makespan:
            meilleur_makespan = min_makespan
            meilleur_solution = population[makespans.index(min_makespan)][:]

        historique_fitness.append(meilleur_makespan)

        # Sélection par Roulette
        total_fitness = sum(fitnesses)
        if total_fitness == 0:
            probas_roulette = [1 / population_size] * population_size
        else:
            probas_roulette = [f / total_fitness for f in fitnesses]

        nouvelle_population = []
        meilleur_idx = makespans.index(min(makespans))
        nouvelle_population.append(population[meilleur_idx][:])

        while len(nouvelle_population) < population_size:
            parent1_idx = random.choices(range(population_size),
                                         weights=probas_roulette, k=1)[0]
            parent2_idx = random.choices(range(population_size),
                                         weights=probas_roulette, k=1)[0]

            parent1 = population[parent1_idx]
            parent2 = population[parent2_idx]

            enfant = croisement_uniform(parent1, parent2)

            if random.random() < mutation_rate:
                enfant = mutation(enfant, n_machines)

            nouvelle_population.append(enfant)

        population = nouvelle_population[:population_size]

    return meilleur_solution, meilleur_makespan, historique_fitness


if __name__ == "__main__":
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    sol, makespan, _ = algorithme_genetique_roulette(processing_times, n_machines)
    print(f"Makespan: {makespan:.2f}")
    print(f"Solution: {sol}")

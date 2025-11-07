"""
ORDONNANCEMENT - RECUIT SIMULÉ
==============================
Problème d'ordonnancement sur machines parallèles
"""

import random
import math


def evaluate(solution, processing_times):
    """Évalue le makespan (charge maximale sur une machine)"""
    m = max(solution) + 1
    machine_loads = [0] * m

    for task, machine in enumerate(solution):
        machine_loads[machine] += processing_times[task]

    return max(machine_loads)


def get_neighbor(solution, n_machines):
    """Génère un voisin en changeant la machine d'une tâche"""
    new_solution = solution[:]
    task_idx = random.randint(0, len(solution) - 1)
    new_machine = random.randint(0, n_machines - 1)
    new_solution[task_idx] = new_machine
    return new_solution


def recuit_simule(processing_times, n_machines=3, temperature_initiale=100,
                  refroidissement=0.95, iterations_par_temp=50):
    """
    Recuit Simulé pour le problème d'ordonnancement
    """
    n_tasks = len(processing_times)

    solution_actuelle = [random.randint(0, n_machines - 1) for _ in range(n_tasks)]
    meilleur_solution = solution_actuelle[:]
    meilleur_makespan = evaluate(solution_actuelle, processing_times)
    makespan_actuel = meilleur_makespan

    temperature = temperature_initiale
    historique_fitness = []

    while temperature > 0.01:
        for _ in range(iterations_par_temp):
            nouveau_voisin = get_neighbor(solution_actuelle, n_machines)
            nouveau_makespan = evaluate(nouveau_voisin, processing_times)
            delta = nouveau_makespan - makespan_actuel

            if delta < 0 or random.random() < math.exp(-delta / temperature):
                solution_actuelle = nouveau_voisin
                makespan_actuel = nouveau_makespan

                if makespan_actuel < meilleur_makespan:
                    meilleur_solution = solution_actuelle[:]
                    meilleur_makespan = makespan_actuel

            historique_fitness.append(meilleur_makespan)

        temperature *= refroidissement

    return meilleur_solution, meilleur_makespan, historique_fitness


if __name__ == "__main__":
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    sol, makespan, hist = recuit_simule(processing_times, n_machines)
    print(f"Makespan: {makespan:.2f}")
    print(f"Solution: {sol}")

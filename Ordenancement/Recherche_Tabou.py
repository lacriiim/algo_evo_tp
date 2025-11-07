"""
ORDONNANCEMENT - RECHERCHE TABOU
================================
Problème d'ordonnancement sur machines parallèles
Minimisation du makespan
"""

import random


def evaluate(solution, processing_times):
    """Évalue le makespan (charge maximale sur une machine)"""
    m = max(solution) + 1
    machine_loads = [0] * m

    for task, machine in enumerate(solution):
        machine_loads[machine] += processing_times[task]

    return max(machine_loads)


def generate_all_neighbors(solution, n_machines):
    """
    Génère les voisins d'une solution en changeant la machine d'une tâche
    """
    neighbors = []
    for i in range(len(solution)):
        for m in range(n_machines):
            if m != solution[i]:
                new_sol = solution[:]
                new_sol[i] = m
                neighbors.append(new_sol)
    return neighbors


def tabu_search(processing_times, n_machines=3, nombre_iterations=100,
                taille_tabu=10):
    """
    Recherche Tabou pour minimiser le makespan
    """
    n_tasks = len(processing_times)
    solution_actuelle = [random.randint(0, n_machines - 1) for _ in range(n_tasks)]
    meilleur_solution = solution_actuelle[:]
    meilleur_makespan = evaluate(solution_actuelle, processing_times)

    tabu_list = []
    historique_fitness = []

    for iteration in range(nombre_iterations):
        # Génère tous les voisins
        voisins = generate_all_neighbors(solution_actuelle, n_machines)

        # Filtre les voisins tabous
        voisins_non_tabous = [v for v in voisins if v not in tabu_list]

        if not voisins_non_tabous:
            print(f"Arrêt à l'itération {iteration}: pas de voisin valide")
            break

        # Trouver le meilleur voisin
        meilleur_voisin = min(voisins_non_tabous,
                              key=lambda sol: evaluate(sol, processing_times))
        meilleur_voisin_makespan = evaluate(meilleur_voisin, processing_times)

        # Si le voisin améliore la meilleure solution, l'accepter
        # Sinon, l'accepter si ce n'est pas tabou (ou aspiration)
        if (meilleur_voisin not in tabu_list or
                meilleur_voisin_makespan < meilleur_makespan):

            solution_actuelle = meilleur_voisin
            tabu_list.append(solution_actuelle[:])

            # Maintenir la taille de la liste taboue
            if len(tabu_list) > taille_tabu:
                tabu_list.pop(0)

        # Mettre à jour la meilleure solution globale
        if meilleur_voisin_makespan < meilleur_makespan:
            meilleur_solution = meilleur_voisin[:]
            meilleur_makespan = meilleur_voisin_makespan

        historique_fitness.append(meilleur_makespan)

    return meilleur_solution, meilleur_makespan, historique_fitness


if __name__ == "__main__":
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    sol, makespan, hist = tabu_search(processing_times, n_machines)
    print(f"Makespan: {makespan:.2f}")
    print(f"Solution: {sol}")

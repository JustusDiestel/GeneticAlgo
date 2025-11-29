import random

def create_individual():
    return [[random.randint(0,1) for _ in range(32)] for _ in range(32)]

def fitness(target, individual):
    score = 0
    for y in range(32):
        for x  in range(32):
            if target[x][y] == individual[x][y]:
                score += 1

    return score

def mutation(individual, rate = 0.01):
    for y in range(32):
        for x  in range(32):
            if random.random < rate:
                individual[y][x] = 1 - individual[y][x]

    return individual

def crossover(parent1, parent2):
    separation = random.randint(0, 32 - 1 )
    child = parent1[:separation] + parent2[separation:]
    return child

def select(target, population, k = 3):
    choosen = random.sample(population, k)
    choosen.sort(key=lambda ind: fitness(ind, target), reverse=True)
    return choosen[0]

def evolve(target, generations=200, pop_size=50, mutation_rate=0.01):
    population = [create_individual() for _ in range(pop_size)]
    best = None

    for gen in range(generations):
        population = sorted(population,
                            key=lambda ind: fitness(ind, target),
                            reverse=True)
        best = population[0]

        print(f"Gen {gen}: Best fitness = {fitness(best, target)}")

        new_population = [best]  # Elitismus

        while len(new_population) < pop_size:
            parent1 = select(population, target)
            parent2 = select(population, target)
            child = crossover(parent1, parent2)
            child = mutation(child, mutation_rate)
            new_population.append(child)

        population = new_population

    return best




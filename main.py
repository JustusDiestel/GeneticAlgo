import tkinter as tk
import random

GRID_CELLS = 40
SIZE = 400
CELL_SIZE = SIZE // GRID_CELLS
POP_SIZE = 50
GENERATIONS = 1000
MUT_RATE = 0.03

root = tk.Tk()
root.title("Genetic Algorithm PixelArt")
root.configure(bg="skyblue")
root.resizable(False, False)

canvas_target = tk.Canvas(root, bg="white", width=SIZE, height=SIZE)
canvas_target.grid(row=0, column=0, padx=10, pady=10)

canvas_best = tk.Canvas(root, bg="lightgray", width=SIZE, height=SIZE)
canvas_best.grid(row=0, column=1, padx=10, pady=10)

pixels = [[0 for i in range(GRID_CELLS)] for j in range(GRID_CELLS)]


def draw_grid(canvas):
    for i in range(GRID_CELLS + 1):
        pos = i * CELL_SIZE
        canvas.create_line(pos, 0, pos, SIZE, fill="gray")
        canvas.create_line(0, pos, SIZE, pos, fill="gray")


def draw_pixel(canvas, x, y, value):
    color = "black" if value == 1 else "white"
    canvas.create_rectangle(
        x * CELL_SIZE, y * CELL_SIZE,
        (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
        fill=color, outline="gray"
    )


def on_click(event):
    x = event.x // CELL_SIZE
    y = event.y // CELL_SIZE
    if 0 <= x < GRID_CELLS and 0 <= y < GRID_CELLS:
        pixels[y][x] = 1
        draw_pixel(canvas_target, x, y, 1)


def create_individual():
    return [[random.randint(0, 1) for i in range(GRID_CELLS)] for r in range(GRID_CELLS)]


def fitness(individual, target):
    score = 0
    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            if individual[y][x] == target[y][x]:
                score += 1
    return score

def mutation(individual, rate=MUT_RATE):
    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            if random.random() < rate:
                individual[y][x] = 1 - individual[y][x]
    return individual


''' Sehr schlecht
def crossover(parent1, parent2):
    cut = random.randint(0, GRID_CELLS - 1)
    return parent1[:cut] + parent2[cut:]
'''

'''
def crossover(parent1, parent2):
    child = [[0]*GRID_CELLS for _ in range(GRID_CELLS)]
    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            if random.random() < 0.5:
                child[y][x] = parent1[y][x]
            else:
                child[y][x] = parent2[y][x]
    return child
'''

'''
def crossover(parent1, parent2):
    child = [[0]*GRID_CELLS for i in range(GRID_CELLS)]
    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            s = 0
            b = 0
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < GRID_CELLS and 0 <= nx < GRID_CELLS:
                        s += parent1[ny][nx]
                    else:
                        b += 1
            if s >= (9 // 2 - b ) + 1:
                child[y][x] = parent1[y][x]
            else:
                child[y][x] = parent2[y][x]
    return child
'''

def crossover(parent1, parent2):
    child = [[0]*GRID_CELLS for _ in range(GRID_CELLS)]

    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            s1 = 0
            s2 = 0

            # lokales Voting aus beiden Eltern
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < GRID_CELLS and 0 <= nx < GRID_CELLS:
                        s1 += parent1[ny][nx]
                        s2 += parent2[ny][nx]

            # Mehrheit zählt
            if s1 > s2:
                child[y][x] = parent1[y][x]
            elif s2 > s1:
                child[y][x] = parent2[y][x]
            else:
                child[y][x] = random.choice([parent1[y][x], parent2[y][x]])

    return child


'''
def crossover(parent1, parent2):
    child = [[0]*GRID_CELLS for _ in range(GRID_CELLS)]
    block = GRID_CELLS // 4  # Größe anpassbar
    x_cut = random.randint(0, GRID_CELLS - block)
    y_cut = random.randint(0, GRID_CELLS - block)

    # Teilblock übernehmen
    for y in range(block):
        for x in range(block):
            child[y + y_cut][x + x_cut] = parent1[y + y_cut][x + x_cut]

    # Rest von parent2
    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            if child[y][x] == 0 and parent2[y][x] == 1:
                child[y][x] = 1
    return child
'''


def select(population, target, k=5):
    fighters = random.sample(population, k)
    fighters.sort(key=lambda ind: fitness(ind, target), reverse=True)
    return fighters[0]


def draw_best(individual):
    canvas_best.delete("all")
    draw_grid(canvas_best)
    for y in range(GRID_CELLS):
        for x in range(GRID_CELLS):
            draw_pixel(canvas_best, x, y, individual[y][x])
    root.update()


def evolve():
    target = pixels
    population = [create_individual() for i in range(POP_SIZE)]

    for gen in range(GENERATIONS):
        population.sort(key=lambda ind: fitness(ind, target), reverse=True)
        best = population[0]

        print(f"Gen {gen}: Best Fitness = {fitness(best, target)}")

        draw_best(best)

        if fitness(best, target) == GRID_CELLS * GRID_CELLS:
            break

        new_population = [best]

        while len(new_population) < POP_SIZE:
            p1 = select(population, target)
            p2 = select(population, target)
            child = crossover(p1, p2)
            mutation(child, MUT_RATE)
            new_population.append(child)

        population = new_population


def start_ga():
    evolve()


draw_grid(canvas_target)
canvas_target.bind("<Button-1>", on_click)

btn_start = tk.Button(root, text="Evolution starten", command=start_ga)
btn_start.grid(row=1, column=0, columnspan=2, pady=10)

draw_grid(canvas_best)

root.mainloop()
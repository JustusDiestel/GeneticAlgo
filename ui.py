import tkinter as tk

GRID_CELLS = 32
SIZE = 600
CELL_SIZE = SIZE // GRID_CELLS

root = tk.Tk()
root.title("Genetic Algorithm")
root.configure(bg="skyblue")
root.geometry(f"{SIZE}x{SIZE}")
root.resizable(False, False)

canvas = tk.Canvas(root, bg="white", width=SIZE, height=SIZE)
canvas.pack()

pixels = [[0 for _ in range(GRID_CELLS)] for _ in range(GRID_CELLS)]


def draw_grid(event=None):
    for i in range(GRID_CELLS + 1):
        pos = i * CELL_SIZE
        canvas.create_line(pos, 0, pos, SIZE, fill="gray", tags="grid")
        canvas.create_line(0, pos, SIZE, pos, fill="gray", tags="grid")

def on_click(event):
    cell_x = event.x // CELL_SIZE
    cell_y = event.y // CELL_SIZE
    pixels[cell_y][cell_x] = 1
    if cell_x < 0 or cell_x >= GRID_CELLS:
        return
    if cell_y < 0 or cell_y >= GRID_CELLS:
        return

    x1 = cell_x * CELL_SIZE
    y1 = cell_y * CELL_SIZE

    canvas.create_rectangle(x1, y1, x1 + CELL_SIZE, y1 + CELL_SIZE,fill="black")
    canvas.bind()

canvas.bind("<Configure>", draw_grid)
canvas.bind("<Button-1>", on_click)







root.mainloop()

# link to chat history with ChatGPT https://chat.openai.com/share/51abd050-4f6a-4382-a373-5ac00fef566e
import matplotlib.pyplot as plt
import numpy as np

size = (20,20)
grid = np.full(size,False,dtype = bool)
print(grid)
glider = np.array([[False,True,False],[False,False,True],[True,True,True]])
middle_x = (size[0] - glider.shape[0]) // 2
middle_y = (size[1] - glider.shape[1]) // 2
grid[middle_x:middle_x + glider.shape[0], middle_y:middle_y + glider.shape[1]] = glider
def count_live_neighbors(grid, x, y):
    """
    Count the number of live neighbors for a given cell (x, y) in the grid.
    """
    neighbors = [(x-1, y-1), (x-1, y), (x-1, y+1), (x, y-1), (x, y+1), (x+1, y-1), (x+1, y), (x+1, y+1)]
    live_count = 0
    for neighbor_x, neighbor_y in neighbors:
        if 0 <= neighbor_x < grid.shape[0] and 0 <= neighbor_y < grid.shape[1]:
            if grid[neighbor_x, neighbor_y]:
                live_count += 1
    return live_count
def evolve(grid):
    """
    Evolve the grid based on the rules of Conway's Game of Life.
    """
    new_grid = grid.copy()
    for x in range(grid.shape[0]):
        for y in range(grid.shape[1]):
            live_neighbors = count_live_neighbors(grid, x, y)
            if grid[x, y]:
                # Rule 1: Underpopulation
                if live_neighbors < 2:
                    new_grid[x, y] = False
                # Rule 2: Stasis
                elif 2 <= live_neighbors <= 3:
                    new_grid[x, y] = True
                # Rule 3: Overpopulation
                elif live_neighbors > 3:
                    new_grid[x, y] = False
            else:
                # Rule 4: Reproduction
                if live_neighbors == 3:
                    new_grid[x, y] = True
    return new_grid
try:
    k = int(input("Enter the number of steps (k): "))
    if k <= 0:
        raise ValueError
except ValueError:
    print("Please enter a positive integer for k.")
    exit(1)
# Iterate and evolve the grid for k steps
for step in range(k):
    grid = evolve(grid)  

# Save the final state as an image
plt.imshow(grid, cmap='binary')
plt.title('Final State')
plt.savefig('game_of_life.png')
print('game_of_life.png')


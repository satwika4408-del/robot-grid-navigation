grid = [
    [0, 0, 1, 1, 0],
    [1, 0, 0, 0, 0],
    [0, 0, 1, 1, 1],
    [1, 0, 0, 0, 0],
    [0, 1, 1, 1, 0]
]

robot_IS = [0, 0]
robot_GS = [4, 4]

grid[robot_IS[0]][robot_IS[1]] = "R"
grid[robot_GS[0]][robot_GS[1]] = "G"

def print_grid():
    for row in grid:
        print(row)
    print()

def robot_movement():
    steps = 0  

    while True:
        direction = input("Enter direction (UP/DOWN/LEFT/RIGHT): ").upper()

        new_row = robot_IS[0]
        new_col = robot_IS[1]

        if direction == "UP":
            new_row -= 1
        elif direction == "DOWN":
            new_row += 1
        elif direction == "LEFT":
            new_col -= 1
        elif direction == "RIGHT":
            new_col += 1
        else:
            print("Invalid input!")
            continue

        
        if not (0 <= new_row < len(grid) and 0 <= new_col < len(grid[0])):
            print("Out of bounds!")
            continue

        if grid[new_row][new_col] == 1:
            print("Obstacle ahead! Can't move.")
            continue

        
        if [new_row, new_col] == robot_IS:
            print("You're already there!")
            continue

        
        if steps >= 20:
            print("Too many steps! Game over.")
            break

       
        if grid[new_row][new_col] == "G":
            grid[robot_IS[0]][robot_IS[1]] = 0
            robot_IS[0], robot_IS[1] = new_row, new_col
            grid[new_row][new_col] = "R"
            print_grid()
            print(" Goal Reached!")
            break

        
        grid[robot_IS[0]][robot_IS[1]] = 0
        robot_IS[0], robot_IS[1] = new_row, new_col
        grid[new_row][new_col] = "R"

        steps += 1

        print_grid()
        print("Steps taken:", steps)

print_grid()
robot_movement()
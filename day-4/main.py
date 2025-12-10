f = open("input-2.txt")

input = f.read()

lines = input.split()
grid = []
keep_running = True
rolls_available_count = 0

def print_grid(our_grid):
    for i in range(0, len(our_grid)):
        display_line = ""
        for j in range(0, len(our_grid[i])):
            display_line += our_grid[i][j]
        print(display_line)




for line in lines:
    col = []
    for i in range(0, len(line)):

        col.append(line[i])
    grid.append(col)

# Check
while(keep_running):
    removed = 0
    for i in range(0, len(grid)):
        display_line = ""
        for j in range(0, len(grid[i])):
            current_display_char = grid[i][j]
            if grid[i][j] == '@':
                rolls_count = 0
                
                if i != 0:
                    if j != 0:
                        if grid[i-1][j-1] == '@':
                            rolls_count += 1
                    if grid[i-1][j] == '@':
                        rolls_count += 1
                    if j != len(grid[i]) - 1:
                        if grid[i-1][j+1] == '@':
                            rolls_count += 1

                if j != 0:
                    if grid[i][j-1] == '@':
                        rolls_count += 1
                if j != len(grid[i]) - 1:
                    if grid[i][j+1] == '@':
                        rolls_count += 1

                if i != len(grid) - 1:
                    if j != 0:
                        if grid[i+1][j-1] == '@':
                            rolls_count += 1
                    if grid[i+1][j] == '@':
                        rolls_count += 1
                    if j != len(grid[i]) - 1:
                        if grid[i+1][j+1] == '@':
                            rolls_count += 1
                
                if rolls_count <= 3:
                    rolls_available_count += 1
                    current_display_char = 'x'
                    grid[i][j] = 'x'
                    removed += 1

            display_line += current_display_char
        print(f"{display_line}         {grid[i]}")
    if removed == 0:
        keep_running = False

print('\n')
print(rolls_available_count)
        
            

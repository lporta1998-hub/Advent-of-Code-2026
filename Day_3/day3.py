with open("input3.txt") as f:
    grid = f.read().strip().splitlines()
R=len(grid)
C = len(grid[0])
count =0
for r in range(R):
    for c in range(C):
        M =min(R-1-r, C-1-c)
        for s in range(1, M+1):
            if (grid[r][c] == "#" and grid[r][c+s] == "#" and grid[r+s][c] == "#" and grid[r+s][c+s] == "#"):
                count +=1

print(count)

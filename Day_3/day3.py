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

trees = {(r, c) for r, row in enumerate(grid)
         for c, col in enumerate(row) if col == "#"}
conteggio=0
for (r1, c1) in trees:
    for (r2, c2) in trees:
        a, b = r2 - r1, c2 - c1
        if a >= 0 and b >=1:
            if (r1 +a+b, c1 + b - a) in trees and (r1+b, c1 -a) in trees:
                conteggio +=1

print(conteggio)
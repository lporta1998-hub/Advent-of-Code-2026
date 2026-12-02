from collections import Counter

colors = "roygbv"
def distance(program: str) -> int:
    pos = 0
    total = 0
    for c in program:
        t = colors.index(c)
        total += (t - pos - 1) % 6 +1
        pos = t
    return total


def riordina(program:str) -> str:
    counts = Counter(colors.index(c) for c in program)
    pos, out = 0, []
    for _ in program:
        for k in range(6):
            t = (pos - k) % 6
            if counts[t] > 0:
                counts[t] -= 1
                out.append(colors[t])
                pos=t
                break
    return "".join(out)

with open("input2.txt") as f:
    # print(distance(f.read().strip()))
    # print(distance(riordina(f.read().strip())))
    program = f.read().strip()

print(distance(program)) #primo quesito
print(distance(riordina(program))) # secondo quesito
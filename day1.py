import re
from collections import Counter
from math import prod

with open("input.txt") as f:
    ids = re.findall(r"\d+", f.read())

#top3 = Counter(ids).most_common(3) primo questito
top3 = Counter(ids).most_common()[-3:]
print(top3)
print(prod(int(i) for i, _ in top3))
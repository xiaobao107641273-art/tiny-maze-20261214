import os
import re
from collections import deque

path = next(os.scandir('/input')).path
text = open(path).read()
answers = []
for cols, block in re.findall(r'\d+ (\d+)\n((?:[.#SE]+\n)+)', text):
    width = int(cols) + 1
    grid = block.replace('\n', '#')
    start = grid.find('E')
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x = queue.popleft()
        for y in (x - 1, x + 1, x - width, x + width):
            if 0 <= y < len(grid) and grid[y] != '#' and y not in dist:
                dist[y] = dist[x] + 1
                queue.append(y)
    answers.append(str(dist.get(grid.find('S'), -1)))
open('/output/' + path[7:-2] + 'out', 'w').write('\n'.join(answers))

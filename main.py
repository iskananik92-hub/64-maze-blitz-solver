"""64-Maze Blitz: fastest Python shortest-path solver.

Reads a batch of grid mazes from /input/<id>.in and writes one line per
maze to /output/<id>.out: the minimum number of 4-directional steps from
'S' to 'E', or -1 if unreachable. Python 3.13, standard library only.

Method: breadth-first search over a flat grid padded with a wall border,
so neighbours never need bounds checks. The search runs layer by layer
with plain lists as frontiers (no deque, no per-cell tuples, dicts or
sets in the hot loop) and stops the moment the exit is first reached.
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def solve_one(tokens, pos):
    """Solve one maze starting at tokens[pos] ('R C' then R rows).

    Returns (answer, new_pos).
    """
    rows = int(tokens[pos])
    cols = int(tokens[pos + 1])
    pos += 2
    width = cols + 2
    grid = bytearray(b"#" * ((rows + 2) * width))
    for r in range(rows):
        row = tokens[pos]
        pos += 1
        grid[(r + 1) * width + 1:(r + 1) * width + 1 + cols] = row
    start = grid.find(START)
    goal = grid.find(EXIT)

    dist = [-1] * len(grid)
    dist[start] = 0
    frontier = [start]
    steps = 0
    answer = -1
    while frontier:
        steps += 1
        nxt = []
        append = nxt.append
        done = False
        for cur in frontier:
            up = cur - width
            if grid[up] != WALL and dist[up] < 0:
                dist[up] = steps
                if up == goal:
                    done = True
                    break
                append(up)
            down = cur + width
            if grid[down] != WALL and dist[down] < 0:
                dist[down] = steps
                if down == goal:
                    done = True
                    break
                append(down)
            left = cur - 1
            if grid[left] != WALL and dist[left] < 0:
                dist[left] = steps
                if left == goal:
                    done = True
                    break
                append(left)
            right = cur + 1
            if grid[right] != WALL and dist[right] < 0:
                dist[right] = steps
                if right == goal:
                    done = True
                    break
                append(right)
        if done:
            answer = steps
            break
        frontier = nxt
    return answer, pos


def main():
    in_dir = "/input"
    out_dir = "/output"
    in_name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    tokens = data.split()
    total = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(total):
        answer, pos = solve_one(tokens, pos)
        answers.append(str(answer))
    os.makedirs(out_dir, exist_ok=True)
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()

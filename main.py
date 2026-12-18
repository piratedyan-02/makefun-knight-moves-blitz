"""Knight Moves Blitz: exact minimum knight moves on blocked boards.

Reads from stdin (or the single /input/<id>.in file when present):
T, then per case "H W" followed by H rows of S, G, . and #.
Prints one integer per case: the exact minimum number of knight
jumps from S to G (landing only on S, G or .), or -1 if unreachable.

Method: bidirectional BFS expanding the smaller frontier one level
at a time, with one signed distance array per board. Standard
library only, deterministic, no network.
"""

import os
import sys

MOVES = ((1, 2), (2, 1), (2, -1), (1, -2),
         (-1, -2), (-2, -1), (-2, 1), (-1, 2))


def solve_board(rows, h, w):
    start = goal = -1
    blocked = bytearray(h * w)
    for r, row in enumerate(rows):
        base = r * w
        for c, ch in enumerate(row):
            if ch == 35:  # '#'
                blocked[base + c] = 1
            elif ch == 83:  # 'S'
                start = base + c
            elif ch == 71:  # 'G'
                goal = base + c
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0
    # dist > 0: reached from S in dist-1; dist < 0: from G in -dist-1.
    dist = [0] * (h * w)
    dist[start] = 1
    dist[goal] = -1
    front_s = [start]
    front_g = [goal]
    depth_s = 0
    depth_g = 0
    best = -1
    while front_s and front_g:
        if best >= 0 and depth_s + depth_g >= best:
            break
        # Expand the smaller frontier; sign marks the side.
        if len(front_s) <= len(front_g):
            front, sign = front_s, 1
            depth_s += 1
            depth = depth_s
        else:
            front, sign = front_g, -1
            depth_g += 1
            depth = depth_g
        nxt = []
        for cell in front:
            r, c = divmod(cell, w)
            for dr, dc in MOVES:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < h and 0 <= nc < w:
                    ncell = nr * w + nc
                    d = dist[ncell]
                    if d == 0:
                        if not blocked[ncell]:
                            dist[ncell] = sign * (depth + 1)
                            nxt.append(ncell)
                    elif (d > 0) != (sign > 0):
                        cand = depth + abs(d) - 1
                        if best < 0 or cand < best:
                            best = cand
        if sign > 0:
            front_s = nxt
        else:
            front_g = nxt
    return best


def solve(data):
    lines = data.splitlines()
    if not lines:
        return ""
    idx = 0
    # Skip blank leading lines.
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx >= len(lines):
        return ""
    t = int(lines[idx].split()[0])
    idx += 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        if idx >= len(lines):
            break
        parts = lines[idx].split()
        idx += 1
        h, w = int(parts[0]), int(parts[1])
        rows = []
        while len(rows) < h and idx < len(lines):
            row = lines[idx].strip()
            idx += 1
            if row:
                rows.append(row.encode() if isinstance(row, str) else row)
        out.append(str(solve_board(rows, h, w)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    inputs = [n for n in names if n.endswith(".in")]
    if inputs:
        os.makedirs(out_dir, exist_ok=True)
        for name in inputs:
            with open(os.path.join(in_dir, name), "rb") as fh:
                result = solve(fh.read().decode())
            out_name = name[:-3] + ".out"
            with open(os.path.join(out_dir, out_name), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()

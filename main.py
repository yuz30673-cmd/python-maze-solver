#!/usr/bin/env python3
"""Fastest maze solver: read /input/<id>.in, write /output/<id>.out.

Input: T, then T mazes each "R C" + R rows of . # S E.
Output: T lines, shortest 4-direction steps S->E, or -1.
"""
import os
import sys
from collections import deque


def solve_one(grid, R, C):
    start = goal = -1
    for i, ch in enumerate(grid):
        if ch == 83:  # S
            start = i
        elif ch == 69:  # E
            goal = i
    dist = [-1] * (R * C)
    dist[start] = 0
    q = deque([start])
    while q:
        cur = q.popleft()
        if cur == goal:
            return dist[cur]
        r, c = divmod(cur, C)
        d = dist[cur] + 1
        if r > 0:
            n = cur - C
            if dist[n] < 0 and grid[n] != 35:
                dist[n] = d
                q.append(n)
        if r < R - 1:
            n = cur + C
            if dist[n] < 0 and grid[n] != 35:
                dist[n] = d
                q.append(n)
        if c > 0:
            n = cur - 1
            if dist[n] < 0 and grid[n] != 35:
                dist[n] = d
                q.append(n)
        if c < C - 1:
            n = cur + 1
            if dist[n] < 0 and grid[n] != 35:
                dist[n] = d
                q.append(n)
    return -1


def run(data):
    # Maze rows contain no spaces, so whitespace split gives clean tokens.
    it = iter(data.split())
    try:
        T = int(next(it))
    except StopIteration:
        return ""
    out = []
    for _ in range(T):
        R = int(next(it)); C = int(next(it))
        rows = [next(it) for _ in range(R)]
        grid = b"".join(r.encode() if isinstance(r, str) else r for r in rows)
        out.append(str(solve_one(grid, R, C)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    files = []
    if os.path.isdir(in_dir):
        files = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if files:
        name = files[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read().decode()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(run(data))
    else:
        sys.stdout.write(run(sys.stdin.read()))


if __name__ == "__main__":
    main()

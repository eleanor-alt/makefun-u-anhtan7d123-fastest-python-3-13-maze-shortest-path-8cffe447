import os

WALL = 35  # '#'


def solve_maze(rows):
    c = len(rows[0])
    flat = b"".join(rows)
    s = flat.find(b"S")
    e = flat.find(b"E")
    sr, sc = divmod(s, c)
    er, ec = divmod(e, c)
    manhattan = abs(sr - er) + abs(sc - ec)

    # Adjacent (or coincident) endpoints need no search at all.
    if manhattan <= 1:
        return manhattan

    # No walls anywhere: the shortest path is the Manhattan distance.
    # ``in`` stops at the first wall instead of counting every cell.
    if b"#" not in flat:
        return manhattan

    # Pad the grid with a wall border so neighbour steps need no bounds
    # checks and can never wrap around an edge. Building the padded
    # grid with one C-level join beats repeated bytearray appends.
    stride = c + 2
    wall_row = b"#" * stride
    grid = b"".join(
        [wall_row] + [b"#" + r + b"#" for r in rows] + [wall_row]
    )

    start = (sr + 1) * stride + sc + 1
    goal = (er + 1) * stride + ec + 1

    # One distance array, sign-encoded: 0 = unseen, +(d+1) = reached from
    # S in d moves, -(d+1) = reached from E in d moves.
    dist = [0] * len(grid)
    dist[start] = 1
    dist[goal] = -1
    front_f = [start]
    front_b = [goal]
    depth_f = 0
    depth_b = 0
    wall = WALL

    # Bidirectional BFS, one whole level at a time, always expanding the
    # smaller frontier. The first level that touches the other side's
    # region holds the shortest path; its best candidate is the answer.
    while front_f and front_b:
        if len(front_f) <= len(front_b):
            depth_f += 1
            nd = depth_f + 1
            # Hoist the per-level candidate arithmetic out of the inner
            # loop: cand == base_f - v for every meeting neighbour.
            base_f = depth_f - 1
            nxt = []
            append = nxt.append
            # Sentinel best: one comparison per candidate instead of
            # the old ``best < 0 or cand < best`` pair.
            best = 1 << 30
            for cell in front_f:
                nb = cell - stride
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v < 0:
                    cand = base_f - v
                    if cand < best:
                        best = cand
                nb = cell + stride
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v < 0:
                    cand = base_f - v
                    if cand < best:
                        best = cand
                nb = cell - 1
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v < 0:
                    cand = base_f - v
                    if cand < best:
                        best = cand
                nb = cell + 1
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v < 0:
                    cand = base_f - v
                    if cand < best:
                        best = cand
            if best != 1 << 30:
                return best
            front_f = nxt
        else:
            depth_b += 1
            nd = -(depth_b + 1)
            # Same hoisting as the forward side: cand == base_b + v.
            base_b = depth_b - 1
            nxt = []
            append = nxt.append
            best = 1 << 30
            for cell in front_b:
                nb = cell - stride
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v > 0:
                    cand = base_b + v
                    if cand < best:
                        best = cand
                nb = cell + stride
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v > 0:
                    cand = base_b + v
                    if cand < best:
                        best = cand
                nb = cell - 1
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v > 0:
                    cand = base_b + v
                    if cand < best:
                        best = cand
                nb = cell + 1
                v = dist[nb]
                if v == 0:
                    if grid[nb] != wall:
                        dist[nb] = nd
                        append(nb)
                elif v > 0:
                    cand = base_b + v
                    if cand < best:
                        best = cand
            if best != 1 << 30:
                return best
            front_b = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    # Tolerate CRLF input files without changing LF behaviour.
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")

    answers = []
    for part in data.split(b"\n\n"):
        rows = part.split(b"\n")
        if rows and rows[-1] == b"":
            rows.pop()
        if not rows:
            continue
        answers.append(str(solve_maze(rows)))

    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(("\n".join(answers) + "\n").encode())


main()

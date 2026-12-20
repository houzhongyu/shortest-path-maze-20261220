import posix

TR_BITS = bytearray(b'0' * 256)
TR_BITS[46] = TR_BITS[83] = TR_BITS[69] = 49
TR_TABLE = bytes(TR_BITS)


def has_open_neighbor(buf, idx, row, col, rows, cols, step):
    if col > 0 and buf[idx - 1] != 35:
        return True
    if col + 1 < cols and buf[idx + 1] != 35:
        return True
    if row > 0 and buf[idx - step] != 35:
        return True
    if row + 1 < rows and buf[idx + step] != 35:
        return True
    return False


def walk_corridor(grid, start_pos, exit_pos, step):
    pad = b'#' * step
    buf = bytearray(pad)
    buf += grid
    buf += pad
    s0 = start_pos + step
    e0 = exit_pos + step
    buf[s0] = 1
    buf[e0] = 2
    fa = [s0]
    fb = [e0]
    ta = 1
    tb = 2
    d = 0
    while fa and fb:
        if len(fa) > len(fb):
            fa, fb = fb, fa
            ta, tb = tb, ta
        d += 1
        nf = []
        nf_add = nf.append
        for u in fa:
            v = u - 1
            c = buf[v]
            if c == 46:
                buf[v] = ta
                nf_add(v)
            elif c == tb:
                return d
            v = u + 1
            c = buf[v]
            if c == 46:
                buf[v] = ta
                nf_add(v)
            elif c == tb:
                return d
            v = u - step
            c = buf[v]
            if c == 46:
                buf[v] = ta
                nf_add(v)
            elif c == tb:
                return d
            v = u + step
            c = buf[v]
            if c == 46:
                buf[v] = ta
                nf_add(v)
            elif c == tb:
                return d
        fa = nf
    return -1


def solve_maze(blob):
    first_nl = blob.find(10)
    rows, cols = map(int, blob[:first_nl].split())
    step = cols + 1
    body_len = rows * step
    grid = blob[first_nl + 1 : first_nl + 1 + body_len]
    start_pos = grid.find(83)
    exit_pos = grid.find(69)
    sr, sc = divmod(start_pos, step)
    er, ec = divmod(exit_pos, step)
    dist = abs(sr - er) + abs(sc - ec)
    if dist == 1 or 35 not in grid:
        return dist
    if not has_open_neighbor(grid, start_pos, sr, sc, rows, cols, step):
        return -1
    if not has_open_neighbor(grid, exit_pos, er, ec, rows, cols, step):
        return -1
    if rows <= 2 or cols <= 2:
        return walk_corridor(grid, start_pos, exit_pos, step)

    s_bit = 1 << (body_len - 1 - start_pos)
    e_bit = 1 << (body_len - 1 - exit_pos)
    unseen = int(grid.translate(TR_TABLE), 2) ^ (s_bit | e_bit)
    front_a = s_bit
    front_b = e_bit
    depth = 0
    while front_a and front_b:
        depth += 1
        nxt = (front_a << 1) | (front_a >> 1) | (front_a << step) | (front_a >> step)
        if nxt & front_b:
            return depth
        nxt &= unseen
        if not nxt:
            return -1
        unseen ^= nxt
        front_a, front_b = front_b, nxt
        if depth == 32 and (front_a.bit_count() + front_b.bit_count()) <= 8:
            return walk_corridor(grid, start_pos, exit_pos, step)
    return -1


def main():
    fname, = posix.listdir('/input')
    data = open('/input/' + fname, 'rb').read()
    ans = solve_maze(data)
    open('/output/' + fname[:-2] + 'out', 'w').write(f'{ans}\n')


main()

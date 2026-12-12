"""Small exact checks for the examples. These checks have no role in the general proofs."""

from collections import Counter, defaultdict
from itertools import product


def check_bar_cycle():
    u, v = 1, 2  # two independent bits of C_2 x C_2
    chain = Counter()
    for triple in ((u, u, u), (u, 0, u)):
        for i in range(4):
            chain[triple[:i] + (v,) + triple[i:]] += (-1) ** (3 - i)
    boundary = Counter()
    value = 0
    for t, m in chain.items():
        boundary[t[1:]] += m
        for i in range(1, 4):
            merged = t[: i - 1] + (t[i - 1] ^ t[i],) + t[i + 1 :]
            boundary[merged] += (-1) ** i * m
        boundary[t[:-1]] += m
        a, b, c, d = t
        value += m * (a & 1) * ((b >> 1) ^ (b & 1)) * (c & 1) * (d >> 1)
    assert not any(boundary.values())
    assert value % 2 == 1
    for mask in range(1 << 9):
        def pair(a, b):
            return 0 if not a or not b else (mask >> (3 * (a - 1) + b - 1)) & 1

        assert sum(m * pair(a, b) * pair(c, d) for (a, b, c, d), m in chain.items()) % 2 == 0
    print("Bar example: integral boundary zero, phase 1/2 modulo one.")
    print("Split extension: all 512 normalized binary two-cochains pair to zero after squaring.")


def check_scalar_descent():
    """Verify the local input-label identities of (9.3) on the small nonsplit example."""
    G = range(4)

    def chi(a, b):
        return (a & 1) * (b >> 1)

    def omega(a, b):
        return a & b & 1

    def lam(g, h):
        return chi(g, h) ^ omega(g, h)

    def triangle(g, a, b, c, t):
        return chi(a ^ b, b ^ c) * (chi(g, c) ^ omega(g, t))

    def edge(g, h, a, b):
        return lam(g, h) * chi(a, a ^ b)

    def corner(g, h, k, a):
        return lam(g, h) * chi(k, a)

    for g, h, a, b, c, t in product(G, repeat=6):
        delta = (triangle(g, h ^ a, h ^ b, h ^ c, h ^ t)
                 ^ triangle(g ^ h, a, b, c, t) ^ triangle(h, a, b, c, t))
        assert delta == edge(g, h, a, b) ^ edge(g, h, b, c) ^ edge(g, h, a, c)
    for g, h, k, a, b in product(G, repeat=5):
        delta = (edge(g, h, k ^ a, k ^ b) ^ edge(g, h ^ k, a, b)
                 ^ edge(g ^ h, k, a, b) ^ edge(h, k, a, b))
        assert delta == corner(g, h, k, a) ^ corner(g, h, k, b)
    for g, h, k, j, a in product(G, repeat=5):
        delta = (corner(g, h, k, j ^ a) ^ corner(g, h, k ^ j, a)
                 ^ corner(g, h ^ k, j, a) ^ corner(g ^ h, k, j, a) ^ corner(h, k, j, a))
        assert delta == lam(g, h) * chi(k, j)
    print("Nonsplit example: all 4096 triangle, 1024 edge and 1024 corner identities.")


def verify_carry():
    def u(a):
        return (a % 4) // 2

    def f(a, b):
        return (a % 2) * u(b)

    for a, b, c in product(range(4), repeat=3):
        assert (u(a) + u(b) - u(a + b)) % 2 == (a * b) % 2
        assert (f(a, b) - f(a, b + c) + f(a + b, c) - f(b, c)) % 2 == (a * b * c) % 2
    assert sum((a % 2) for a in range(4)) == 2
    print("Cyclic pullback: all 64 triples, carry primitive and valuation two.")


def check_wall(n):
    """Compare direct wall routing with the four gate steps on a square torus."""
    coords = list(product(range(n), repeat=2))

    def at(i, j):
        return (i % n, j % n)

    def edge(a, b):
        return tuple(sorted((a, b)))

    # One slot for each incident face. Darts for a face are counterclockwise.
    face = {}
    slots = defaultdict(list)
    incoming = defaultdict(list)
    outgoing = defaultdict(list)
    for f in coords:
        i, j = f
        corners = (f, at(i + 1, j), at(i + 1, j + 1), at(i, j + 1))
        face[f] = []
        for a, b in zip(corners, corners[1:] + corners[:1]):
            e = edge(a, b)
            p = (f, e)
            slots[e].append(p)
            incoming[b].append(p)
            outgoing[a].append(p)
            face[f].append(p)
    assert all(len(ps) == 2 for ps in slots.values())
    # Preferred slot belongs to the upper (horizontal) or right (vertical) face.
    preferred = {}
    turn = {}
    for i, j in coords:
        f = i, j
        east, north, west, south = (
            edge(f, at(i + di, j + dj)) for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1))
        )
        preferred[east], preferred[north] = (f, east), (f, north)
        turn[f] = {north: east, east: north, south: west, west: south}

    def direct(bits):
        """Route only the preferred edge registers following the wall pairing."""
        out = {p: p for ps in slots.values() for p in ps}
        wall = {e for e, (l, r) in slots.items() if bits[l[0]] != bits[r[0]]}
        pair = {}
        for x in coords:
            marked = [e for e in turn[x] if e in wall]
            assert len(marked) in (0, 2, 4)
            for e in marked:
                pair[x, e] = next(t for t in marked if t != e) if len(marked) == 2 else turn[x][e]
        for x in coords:
            for f, e in incoming[x]:
                if e in wall and bits[f]:
                    target = pair[x, e]
                    assert any(bits[g] and ep == target for g, ep in outgoing[x])
                    out[preferred[e]] = preferred[target]
        return out

    all_slots = {p for ps in slots.values() for p in ps}

    def four_steps(bits):
        """Compute the destination of each slot from actual gate permutations."""
        out = {p: p for p in all_slots}

        def compose(permutation):
            nonlocal out
            assert len(permutation) == len(set(permutation.values()))
            assert set(permutation) == set(permutation.values())
            out = {p: permutation.get(q, q) for p, q in out.items()}

        align, undo, cycles = {}, {}, {}
        for e, (a, b) in slots.items():
            if bits[a[0]] and bits[b[0]]:
                undo[a], undo[b] = b, a
            elif bits[a[0]] != bits[b[0]] and not bits[preferred[e][0]]:
                align[a], align[b] = b, a
        compose(align)
        for f, cc in face.items():
            if bits[f]:
                cycles.update(dict(zip(cc, cc[1:] + cc[:1])))
        compose(cycles)
        for x in coords:
            arrivals = {}
            for p in incoming[x]:
                f, e = p
                if bits[f]:
                    cc = face[f]
                    arrivals[e] = cc[(cc.index(p) + 1) % 4]
            exits = {e: (f, e) for f, e in outgoing[x] if bits[f]}
            occupied_out = set(exits) - set(arrivals)
            route = {}
            for e, p in arrivals.items():
                target = e if e in exits else (
                    next(iter(occupied_out)) if len(occupied_out) == 1 else turn[x][e]
                )
                route[p] = exits[target]
            compose(route)
        compose(undo)
        compose(align)
        return out

    for state in product(range(2), repeat=n * n):
        bits = dict(zip(coords, state))
        forward = four_steps(bits)
        assert direct(bits) == forward
        inverse = direct({f: 1 - bit for f, bit in bits.items()})
        assert all(inverse[forward[p]] == p for p in all_slots)
    print(f"Wall on {n} x {n}: {2 ** (n*n)} configurations, {len(all_slots)} slots, exact routing and inverse.")


def check_clifford(n):
    """Check the quadratic law of the triangle gates on a generating basis."""
    sites = list(product(range(n), repeat=2))
    edges = [(kind, f) for kind in "HVD" for f in sites]
    index = {e: i for i, e in enumerate(edges)}
    ends = defaultdict(dict)
    triangles = []
    stars = defaultdict(int)
    for f in sites:
        x, y = f
        east, north = ((x + 1) % n, y), (x, (y + 1) % n)
        ne = (east[0], north[1])
        for kind, target in zip("HVD", (east, north, ne)):
            a = 1 << index[kind, f]
            stars[f] ^= a
            stars[target] ^= a
        for sign, path in enumerate(((("H", f), ("V", east)), (("V", f), ("H", north)))):
            t = tuple(index[e] for e in (*path, ("D", f)))
            for edge_id in t:
                ends[edge_id][sign] = len(triangles)
            triangles.append(t)
    assert all(set(pair) == {0, 1} for pair in ends.values())

    def circuit(u):
        phase, word = 0, 0  # i^phase times the increasing Majorana monomial
        for a, b, _ in triangles[::2]:
            phase += 2 * ((u >> a) & (u >> b) & 1)
        for i in range(len(edges)):
            if (u >> i) & 1:
                phase += 1
                for sign in (0, 1):
                    j = ends[i][sign]
                    phase += 2 * (word >> (j + 1)).bit_count()
                    word ^= 1 << j
        return phase % 4, word

    def multiply(left, right):
        a, u = left
        b, v = right
        while v:
            bit = v & -v
            a += 2 * (u >> bit.bit_length()).bit_count()
            u ^= bit
            v ^= bit
        return (a + b) % 4, u

    def pairing(u, v):
        result = 0
        for a, b, c in triangles:
            result ^= ((u >> a) & (v >> b)) ^ ((u >> c) & ((v >> a) ^ (v >> b) ^ (v >> c)))
        return result & 1

    elementary = [1 << i for i in range(len(edges))]
    for u, v in product(elementary, repeat=2):
        phase, word = circuit(u ^ v)
        assert multiply(circuit(u), circuit(v)) == ((phase + 2 * pairing(u, v)) % 4, word)
    for star in stars.values():
        assert circuit(star) == (0, 0)
    print(f"Majorana pairs on {n} x {n}: {len(edges)**2} generator pairs, {len(stars)} gradients.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    check_bar_cycle()
    check_scalar_descent()
    verify_carry()
    check_wall(3)
    for length in (3, 4, 5):
        check_clifford(length)

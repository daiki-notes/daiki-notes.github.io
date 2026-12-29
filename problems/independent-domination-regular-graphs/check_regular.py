"""次数4以上の反例を作り、証明で使う条件を1つずつ確かめる（Pythonの標準機能だけで動く）。

  python check_regular.py           一般の作り方（r=4〜8）と、小さい例（r=5,6,8,10,12）を確かめる
  python check_regular.py --write   次数4・135頂点のグラフの辺の一覧を graph_r4.txt に書く

確かめること（記号は本文と同じ。m は r/2 の切り捨てに1を足した数、b は部品の個数）
  骨組み  (a) 確認点の次数は r で、隣はすべて接続点
          (b) 接続点の次数は r-1 で、r が偶数なら接続点は偶数個
          (c) 互いに隣接しない接続点をどう選んでも、隣が1つも選ばれない確認点が残る
  グラフ  単純、連結、r-正則
  上界    本文の辺の集合が、mb 本の極大マッチングである
  下界    どの部品のまわりでも、独立支配集合は m 個以上の頂点を含む
"""
import itertools
import sys
from collections import deque
from pathlib import Path

if not __debug__:
    raise SystemExit("python -O では検査（assert）が働かないので、-O を付けずに実行してください")


class Graph:
    def __init__(self):
        self.adj = {}

    def join(self, u, v):
        assert u != v and v not in self.adj.get(u, ()), f"同じ辺が2回ある: {u} {v}"
        self.adj.setdefault(u, set()).add(v)
        self.adj.setdefault(v, set()).add(u)

    def join_all(self, us, vs):
        for u in us:
            for v in vs:
                self.join(u, v)

    def edges(self):
        order = {v: i for i, v in enumerate(self.adj)}
        return sorted((order[u], order[v]) for u in self.adj for v in self.adj[u] if order[u] < order[v])


def skeleton_general(r):
    """すべての r>=4 に使える骨組み。r-3 個のコピーをつなぐ。"""
    H, copies = Graph(), []
    for k in range(r - 3):
        c0 = ("c0", k)
        ports, checks = [], [c0]
        for i in range(r):
            p = ("p", k, i)
            A = [("A", k, i, j) for j in range(r - 2)]
            B, B2 = ([(name, k, i, j) for j in range(2)] for name in ("B", "B'"))
            c, c2 = ("c", k, i), ("c'", k, i)
            H.join(c0, p)
            H.join_all([p], A)
            H.join_all(B, B2)
            H.join_all([c], A + B)
            H.join_all([c2], A + B2)
            ports += [p] + A + B + B2
            checks += [c, c2]
        copies.append((ports, checks))
    for name, _, *rest in copies[0][0]:
        if name != "p":
            for k, l in itertools.combinations(range(r - 3), 2):
                H.join((name, k, *rest), (name, l, *rest))
    return H, copies


def skeleton_five():
    """次数5の小さい骨組み（接続点20個、確認点8個）。"""
    H, P = Graph(), {(j, e): [("P", j, e, n) for n in range(2)] for j in range(1, 6) for e in (0, 1)}
    for j in range(1, 6):
        H.join_all(P[j, 0], P[j, 1])
    checks = []
    for a, b, g in itertools.product((0, 1), repeat=3):
        c = ("c", a, b, g)
        checks.append(c)
        H.join_all([c], [P[1, a][b]] + P[2 + a, b] + P[4 + b, g])
    return H, [([v for side in P.values() for v in side], checks)]


def skeleton_even(r):
    """6以上の偶数 r の小さい骨組み（接続点 2r 個、確認点 r-2 個）。"""
    assert r >= 6 and r % 2 == 0
    H, P = Graph(), {(j, e): [("P", j, e, n) for n in range(r // 2)] for j in (1, 2) for e in (0, 1)}
    checks = []
    for j in (1, 2):
        H.join_all(P[j, 0], P[j, 1])
    for b, g in itertools.product((0, 1), repeat=2):
        for n in range(1 if b == g else r // 2 - 2):
            c = ("c", b, g, n)
            checks.append(c)
            H.join_all([c], P[1, b] + P[2, g])
    return H, [([v for side in P.values() for v in side], checks)]


def check_skeleton(r, H, copies):
    everything = [v for ports, checks in copies for v in ports + checks]
    assert len(everything) == len(set(everything)) and set(everything) == set(H.adj)
    for ports, checks in copies:
        P = set(ports)
        assert all(len(H.adj[c]) == r and H.adj[c] <= P for c in checks), "(a)"
        assert all(len(H.adj[p]) == r - 1 for p in P) and (r % 2 or len(P) % 2 == 0), "(b)"
        # (c) 1つのコピーの接続点の部分は、完全2部グラフの集まりである（下の assert で確かめる）。
        # 選ぶ接続点は多いほうが確認点を残しにくいので、それぞれで左右の一方をすべて選ぶ場合だけを調べればよい。
        bit = {c: 1 << n for n, c in enumerate(checks)}
        reach, left = {0}, set(P)
        while left:
            one = H.adj[next(iter(left))] & P
            two = H.adj[next(iter(one))] & P
            assert all(H.adj[u] & P == two for u in one) and all(H.adj[u] & P == one for u in two)
            left -= one | two
            x, y = (sum(bit[c] for c in checks if H.adj[c] & side) for side in (one, two))
            reach = {z | x for z in reach} | {z | y for z in reach}
        assert (1 << len(checks)) - 1 not in reach, "(c)"


def attach_parts(r, H, ports):
    """接続点に部品を付け、r-正則グラフにする。"""
    G, parts, size_q = Graph(), [], 1 if r % 2 else 2
    G.adj = {v: set(n) for v, n in H.adj.items()}
    for t in range(0, len(ports), size_q):
        X = [("X", t, j) for j in range(r - 1)]
        Y = [("Y", t, j) for j in range(r - size_q)]
        Q = [("Q", t, j) for j in range(size_q)]
        G.join_all(X, Y + Q)
        pairs = list(zip(Y[::2], Y[1::2])) + list(zip(Q, ports[t:t + size_q]))
        for u, v in pairs:
            G.join(u, v)
        parts.append((X, Y, Q, pairs))
    return G, parts


def least_in_part(r):
    """部品1つと、それに付く接続点だけを取り出す（接続点どうしの辺は無視する）。

    部品の頂点をすべて支配する独立集合を、頂点の少ない順に探し、最初に見つかったものの大きさを返す。
    接続点が支配されることは求めない。部品の頂点の隣はすべてこの範囲にあるので、グラフ全体の独立支配集合から
    この範囲の頂点を取り出すと、いつも、部品の頂点をすべて支配する独立集合になる。
    """
    q = 1 if r % 2 else 2
    X, Y, Q = range(r - 1), range(r - 1, 2 * r - 1 - q), range(2 * r - 1 - q, 2 * r - 1)
    n, near = 2 * r - 1 + q, [0] * (2 * r - 1 + q)
    pairs = [(Y[j], Y[j + 1]) for j in range(0, len(Y), 2)] + [(Q[j], 2 * r - 1 + j) for j in range(q)]
    for u, v in [(x, y) for x in X for y in [*Y, *Q]] + pairs:
        near[u] |= 1 << v
        near[v] |= 1 << u
    for size in range(n + 1):
        for chosen in itertools.combinations(range(n), size):
            bits = sum(1 << v for v in chosen)
            if all(not near[v] & bits for v in chosen) and all(near[v] & bits or bits >> v & 1 for v in range(2 * r - 1)):
                return size


def check_graph(r, G, parts, checks):
    adj, m = G.adj, r // 2 + 1
    assert all(len(near) == r for near in adj.values()), "正則でない"
    start = next(iter(adj))
    seen, queue = {start}, deque([start])
    while queue:
        for v in adj[queue.popleft()] - seen:
            seen.add(v)
            queue.append(v)
    assert len(seen) == len(adj), "連結でない"
    matching = [e for part in parts for e in part[3]]
    covered = {v for e in matching for v in e}
    assert len(covered) == 2 * len(matching) and all(v in adj[u] for u, v in matching)
    assert all(u in covered or v in covered for u in adj for v in adj[u]), "極大でない"
    assert len(matching) == m * len(parts)
    used = set(checks)
    for X, Y, Q, pairs in parts:
        W = set(X) | {v for e in pairs for v in e}
        assert not used & W and len(W) == r - 1 + 2 * m
        used |= W
        assert all(adj[x] == set(Y) | set(Q) for x in X)
        assert all(adj[u] == set(X) | {v} for u, v in pairs) and all(adj[v] == set(X) | {u} for u, v in pairs if v in Y)
    assert used == set(adj)
    return len(adj), len(matching)


def example(r, small=False):
    H, copies = (skeleton_five() if r == 5 else skeleton_even(r)) if small else skeleton_general(r)
    check_skeleton(r, H, copies)
    G, parts = attach_parts(r, H, [p for ports, _ in copies for p in ports])
    assert all(G.adj[v] & H.adj.keys() == H.adj[v] for v in H.adj), "骨組みの部分が変わっている"
    return G, check_graph(r, G, parts, [c for _, checks in copies for c in checks])


def main():
    least = {}
    for small, degrees in ((False, range(4, 9)), (True, (5, 6, 8, 10, 12))):
        print("小さい例" if small else "一般の作り方")
        for r in degrees:
            if r not in least:
                least[r] = least_in_part(r)
                assert least[r] == r // 2 + 1
            G, (n, mb) = example(r, small)
            print(f"  r={r:2}  頂点 {n:5}  辺 {len(G.edges()):6}  極大マッチング {mb:5} 本  独立支配数は {mb + 1:5} 以上  OK")
    data, edges = Path(__file__).with_name("graph_r4.txt"), example(4)[0].edges()
    if "--write" in sys.argv:
        data.write_bytes("".join(f"{u} {v}\n" for u, v in edges).encode("ascii"))
        print("書き出しました:", data.name)
    if data.exists():
        written = [tuple(map(int, line.split())) for line in data.read_text(encoding="ascii").splitlines()]
        assert written == edges, "graph_r4.txt が r=4 のグラフと違う"
        print("graph_r4.txt は、一般の作り方の r=4 のグラフと同じ  OK")
    else:
        print("graph_r4.txt がないので、比べていない")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()

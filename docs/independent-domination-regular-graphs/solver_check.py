"""表の4つのグラフ（r=4,5,6,8）の i(G) と mu*(G) をソルバーで求め、表の値と比べる。

  pip install ortools
  python solver_check.py

ソルバーに渡すのは頂点と辺だけで、グラフの作り方の情報は使わない。
r=4 のグラフは graph_r4.txt から読み、check_regular.py が作るグラフと同じことを確かめてから使う。
"""
import sys
from pathlib import Path

from ortools.linear_solver import pywraplp

from check_regular import example

TABLE = {4: (135, 42, 43), 5: (208, 60, 61), 6: (82, 24, 25), 8: (142, 40, 41)}  # 頂点数、mu*、i


def smallest(count, at_most_one, at_least_one):
    """0か1をとる count 個の変数の和の最小値。最小だと確定できなければ止める。"""
    solver = pywraplp.Solver.CreateSolver("SCIP")
    solver.SetTimeLimit(120_000)  # ミリ秒
    x = [solver.BoolVar(f"x{k}") for k in range(count)]
    for group in at_most_one:
        solver.Add(sum(x[k] for k in group) <= 1)
    for group in at_least_one:
        solver.Add(sum(x[k] for k in group) >= 1)
    solver.Minimize(sum(x))
    if solver.Solve() != pywraplp.Solver.OPTIMAL:
        raise SystemExit("時間内に最小値を確定できませんでした")
    return round(solver.Objective().Value())


def independent_domination(n, edges):
    closed = [{v} for v in range(n)]  # それぞれの頂点と、その隣
    for u, v in edges:
        closed[u].add(v)
        closed[v].add(u)
    return smallest(n, edges, closed)


def maximal_matching(n, edges):
    at = [set() for _ in range(n)]  # それぞれの頂点に集まる辺の番号
    for k, (u, v) in enumerate(edges):
        at[u].add(k)
        at[v].add(k)
    return smallest(len(edges), at, [at[u] | at[v] for u, v in edges])


def main():
    data = Path(__file__).with_name("graph_r4.txt")
    if not data.exists():
        raise SystemExit("graph_r4.txt がない（python check_regular.py --write で作れる）")
    graphs = {4: [tuple(map(int, line.split())) for line in data.read_text(encoding="ascii").splitlines()]}
    if graphs[4] != example(4)[0].edges():
        raise SystemExit("graph_r4.txt が、check_regular.py の作る r=4 のグラフと違う")
    graphs.update({r: example(r, small=True)[0].edges() for r in (5, 6, 8)})
    for r, edges in graphs.items():
        n = 1 + max(map(max, edges))
        simple = all(0 <= u < v for u, v in edges) and len(set(edges)) == len(edges)
        if not simple or any(sum(v in e for e in edges) != r for v in range(n)):
            raise SystemExit(f"r={r} のグラフが、単純な r-正則グラフでない")
        mu, i = maximal_matching(n, edges), independent_domination(n, edges)
        print(f"r={r}  頂点 {n:3}  mu* = {mu}  i = {i}", flush=True)
        if (n, mu, i) != TABLE[r] or i <= mu:
            raise SystemExit("表の値と違う")
    print("4つとも表の値と同じで、i > mu* となる  OK")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()

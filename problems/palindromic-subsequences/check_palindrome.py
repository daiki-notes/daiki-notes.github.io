"""回文部分列の長さについての予想の反例を確かめる（Pythonの標準機能だけで動く）。

  python check_palindrome.py           t=1 から 30 までの W_t、語 V、3つの語のファイルを確かめる
  python check_palindrome.py --write   V、t=9 の W_t、t=21 の W_t を、3つの語のファイルに書く

確かめること（W_t、V、E、L は本文と同じ。U の i 番目が本文の A_i、A の i 番目が本文の a_i に当たる）
  語      W_t の長さが 92t、V の長さが 557 で、文字は 0,1,2,3 の4種類、同じ文字が隣り合う場所がない
  補題1   46項の列 E とその逆順の列についての最大値が30である
  長さ    L を2つの方法で計算し、W_t では 30t+5、V では 185 になる。予想の値 (n-1)/3 と比べる
長さの計算と、予想が成り立つかどうかの判定には、整数だけを使う。
(n-1)/3 は、表示のときだけ小数第2位までに丸める。
"""
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("python -O では検査（assert）が働かないので、-O を付けずに実行してください")

U = "01 03 01 03 02 12 13 02 12 13 03 23 03 23".split()
A = [11, 1, 2, 2, 2, 4, 1, 1, 4, 2, 2, 2, 1, 11]


def word(t):
    """本文の語 W_t。"""
    return "".join(u * (a * t) for u, a in zip(U, A))


# 本文の語 V
V = ("1" + "01" * 66 + "03" * 6 + "01" * 12 + "3" + "03" * 12 + "02" * 12
     + "12" * 24 + "13" * 6 + "1" + "02" * 6 + "12" * 24
     + "3" + "13" * 12 + "03" * 12 + "23" * 12 + "03" * 6 + "23" * 66 + "2")
FILES = {"word_557.txt": V, "word_828.txt": word(9), "word_1932.txt": word(21)}
HERE = Path(__file__).parent


def lemma1():
    """E と、その逆順の列についての、共通する文字の種類の数の和の最大値。"""
    E = [set(u) for u, a in zip(U, A) for _ in range(a)]
    assert len(E) == 46
    row = [0] * 47
    for x in E:
        new = [0]
        for q, y in enumerate(reversed(E), 1):
            new.append(max(new[-1], row[q], row[q - 1] + len(x & y)))
        row = new
    return row[-1]


def longest_palindrome(w):
    """L(w)。右端を1文字ずつ増やしながら、区間 w[i..j] ごとの値 best[i] を求める。"""
    best = [0] * (len(w) + 1)
    for j, c in enumerate(w):
        below = 0       # 1つ前の右端での、区間 w[i+1..j-1] の値
        best[j] = last = 1
        for i in range(j - 1, -1, -1):
            old = best[i]
            if w[i] == c:
                last = below + 2
            elif old > last:
                last = old
            below = old
            best[i] = last
    return best[0]


def common_with_reverse(w):
    """w と、逆順にした w の、最長共通部分列の長さ（表の1行を1つの整数で表す方法）。"""
    full = (1 << len(w)) - 1
    where = {c: sum(1 << i for i, x in enumerate(w) if x == c) for c in set(w)}
    row = full
    for c in reversed(w):
        hit = row & where[c]
        row = ((row + hit) | (row - hit)) & full
    return len(w) - bin(row).count("1")


def examine(w):
    """文字についての条件を確かめ、語の長さ n、L(w)、予想が成り立つかどうかを返す。"""
    assert set(w) == set("0123")
    assert all(x != y for x, y in zip(w, w[1:]))
    length = longest_palindrome(w)
    assert length == common_with_reverse(w)
    return len(w), length, 3 * length >= len(w) - 1


def main():
    if sys.argv[1:] == ["--write"]:
        for name, w in FILES.items():
            (HERE / name).write_text(w + "\n", encoding="ascii", newline="\n")
        return
    assert not sys.argv[1:], "使い方は、このファイルの最初に書いてある"

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    top = lemma1()
    assert top == 30
    print("補題1：46項の列についての最大値は", top)

    print("  t     n   L(W_t)  (n-1)/3   予想")
    for t in range(1, 31):
        n, length, holds = examine(word(t))
        assert n == 92 * t and length == 30 * t + 5 and holds == (t <= 8)
        print(f"{t:3d} {n:5d} {length:8d} {(n - 1) / 3:8.2f}   {'成り立つ' if holds else '成り立たない'}")

    n, length, holds = examine(V)
    assert n == 557 and length == 185 and not holds
    print(f"V は長さ {n}、L(V) = {length}、(n-1)/3 = {(n - 1) / 3:.2f} なので、予想は成り立たない")

    for name, w in FILES.items():
        assert (HERE / name).read_text(encoding="ascii") == w + "\n"
        print(name, "は本文の式で決まる語と一致")
    print("すべて確かめた")


if __name__ == "__main__":
    main()

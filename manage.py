"""公開用サイトを作るプログラム（Python 3.9以上。追加のインストールは不要）。

  python manage.py new 英語の短い名前   問題の下書きを drafts/ に作る
  python manage.py preview             下書きも含めた確認用の画面を preview/ に作る
  python manage.py check               公開してよい状態かを調べる
  python manage.py build               problems/ だけから公開用の docs/ を作る
  python manage.py package 短い名前     problems/ の1つから再現パッケージ（ZIP）を release/ に作る

このプログラムは、インターネットへの公開や送信を一切しない。
"""
import datetime
import hashlib
import html
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "vendor"))
sys.dont_write_bytecode = True
import markdown  # noqa: E402

STATUS = {"未査読": "mid", "計算で確認": "mid", "専門家が確認": "ok", "査読済み": "ok",
          "先行あり": "mid", "誤りあり": "bad", "撤回": "bad"}
KINDS = ("反例", "証明", "記録更新", "計算結果")
FIELDS = ("title", "summary", "kind", "status", "published", "updated", "version", "prior_checked")
SECTIONS = ("問題", "主張", "証明または構成", "検算", "先行研究", "AIの使用", "まだ確認していないこと", "変更履歴")
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PRIVATE = (
    (re.compile(r"[A-Za-z]:[\\/]+Users[\\/]|/(?:c/)?Users/\w|/home/\w"), "PC内のフォルダの場所"),
    (re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), "メールアドレス"),
)
MATHJAX = """<script>MathJax={tex:{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']]}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>"""
esc = html.escape


def read_text(path):
    """文字として読めないファイル（画像など）は None を返す。"""
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return None


def load(folder):
    text = read_text(folder / "index.md") if (folder / "index.md").is_file() else None
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text or "", re.S)
    if not m:
        raise SystemExit(f"{folder.name}: index.md がないか、先頭の --- で囲まれた欄が読めません")
    meta = {}
    for line in m[1].splitlines():
        if line.strip():
            key, sep, value = line.partition(":")
            if not sep:
                raise SystemExit(f"{folder.name}: 先頭の欄の「{line}」に : がありません")
            meta[key.strip()] = value.strip()
    return {"slug": folder.name, "dir": folder, "meta": meta, "body": m[2]}


def folders(name):
    base = ROOT / name
    return sorted(p for p in base.iterdir() if p.is_dir()) if base.is_dir() else []


def site_config():
    return json.loads((ROOT / "site.json").read_text(encoding="utf-8-sig"))


def check_problem(p):
    out, meta = [], p["meta"]
    if not SLUG.fullmatch(p["slug"]):
        out.append("フォルダ名は、半角の英小文字・数字・ハイフンだけにする")
    out += [f"先頭の {f} が空" for f in FIELDS if not meta.get(f)]
    if meta.get("status") not in STATUS:
        out.append("status は次のどれかにする：" + "、".join(STATUS))
    if meta.get("kind") not in KINDS:
        out.append("kind は次のどれかにする：" + "、".join(KINDS))
    for f in ("published", "updated", "prior_checked"):
        try:
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", meta.get(f, "")):
                raise ValueError
            datetime.date.fromisoformat(meta[f])
        except ValueError:
            out.append(f"{f} は 2026-01-01 の形の正しい日付にする")
    if meta.get("doi") and not re.fullmatch(r"10\.\d{4,9}/\S+", meta["doi"]):
        out.append("doi は 10. から始まる番号だけを書く")
    heads = re.findall(r"^## +(.+?)\s*$", p["body"], re.M)
    out += [f"「{s}」の節がない" for s in SECTIONS if s not in heads]
    for f in sorted(x for x in p["dir"].rglob("*") if x.is_file()):
        out += scan(f, f.relative_to(p["dir"]).as_posix())
    return out


def scan(path, name):
    text = read_text(path)
    if text is None:
        return []
    out = []
    for no, line in enumerate(text.splitlines(), 1):
        if "【記入" in line:
            out.append(f"{name} の{no}行目：「【記入」が残っている")
        for pattern, label in PRIVATE:
            if pattern.search(line):
                out.append(f"{name} の{no}行目：{label}らしい文字がある")
    return out


def run_check(problems):
    errors = [("共通", e) for name in ("site.json", "README.md") for e in scan(ROOT / name, name)]
    for p in problems:
        errors += [(p["slug"], e) for e in check_problem(p)]
    for where, e in errors:
        print(f"[要修正] {where}: {e}")
    return not errors


def render(text):
    """Markdown を HTML にする。数式とコードは、記号が崩れないよう先に取り出しておく。"""
    keep = []

    def stash(m):
        if m["code"]:
            return m[0]
        if m["escaped"]:
            return "&#36;"
        block = m["block"] is not None
        tex = esc((m["block"] if block else m["inline"]).strip(), quote=False)
        keep.append(f'<span class="math-block" style="display:block">\\[{tex}\\]</span>' if block else f"\\({tex}\\)")
        return f"zqmath{len(keep) - 1}zq"

    text = re.sub(r"(?P<code>^[ \t]*(?P<f>```+|~~~+)[^\n]*\n.*?^[ \t]*(?P=f)[ \t]*$|(?P<t>`+)(?!`).+?(?<!`)(?P=t)(?!`))"
                  r"|(?P<escaped>\\\$)|\$\$(?P<block>.+?)\$\$"
                  r"|\$(?!\s)(?P<inline>[^$\n]+?)(?<!\s)\$(?!\d)", stash, text, flags=re.S | re.M)
    out = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"], output_format="html")
    out = out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    return re.sub(r"zqmath(\d+)zq", lambda m: keep[int(m[1])], out), bool(keep)


def page(cfg, title, body, up, desc, math=False, banner="", lang="ja"):
    author = esc(cfg["author"])
    link = f' · <a href="{esc(cfg["github"])}">GitHub</a>' if cfg.get("github") else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{author}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{up}style.css">
{MATHJAX if math else ""}
</head>
<body>
{banner}<div class="wrap">
{body}
<footer>{author}{link}</footer>
</div>
</body>
</html>
"""


def status_html(meta):
    s = meta.get("status", "")
    return f'<span class="st {STATUS.get(s, "bad")}">{esc(s)}</span>'


def english_page(cfg, p, dst, banner):
    """en.md（1行目が題名）から en.html を作る。"""
    head, _, rest = read_text(p["dir"] / "en.md").partition("\n")
    title, (body, math) = head.lstrip("# ").strip(), render(rest)
    lead = rest.strip().partition("\n\n")[0].replace("*", "")  # 最初の段落を、検索結果やSNSに出る説明に使う
    facts = f'{esc(cfg["author"])} · version {esc(p["meta"].get("version", ""))} · updated {esc(p["meta"].get("updated", ""))}'
    if p["meta"].get("doi"):
        facts += f' · <a href="https://doi.org/{esc(p["meta"]["doi"])}">doi:{esc(p["meta"]["doi"])}</a>'
    (dst / "en.html").write_text(page(
        cfg, title, f'<nav class="top"><a href="index.html" lang="ja">日本語</a></nav>\n<main><article>\n<h1>{esc(title)}</h1>\n'
        f'<p class="meta">{facts}</p>\n{body}\n</article></main>',
        "../", lead, math, banner, "en"), encoding="utf-8", newline="\n")


def make(out, problems, preview):
    cfg = site_config()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    shutil.copy(ROOT / "assets" / "style.css", out / "style.css")
    (out / ".nojekyll").touch()
    banner = '<div class="draft">確認用の画面です。公開前の下書きを含みます。</div>\n' if preview else ""
    problems = sorted(problems, key=lambda p: (p["meta"].get("updated", ""), p["slug"]), reverse=True)
    items = []
    for p in problems:
        m, dst = p["meta"], out / p["slug"]
        shutil.copytree(p["dir"], dst, ignore=shutil.ignore_patterns("index.md", "en.md", "__pycache__", "*.pyc", ".*"))
        files = sorted(f.relative_to(dst).as_posix() for f in dst.rglob("*") if f.is_file())
        facts = [("状態", status_html(m)), ("種類", esc(m.get("kind", ""))),
                 ("公開日", esc(m.get("published", ""))), ("更新日", esc(m.get("updated", ""))),
                 ("版", esc(m.get("version", ""))), ("先行研究の確認日", esc(m.get("prior_checked", "")))]
        if m.get("doi"):
            facts.append(("DOI", f'<a href="https://doi.org/{esc(m["doi"])}">{esc(m["doi"])}</a>'))
        if files:
            facts.append(("ファイル", "、".join(f'<a href="{esc(f)}">{esc(f)}</a>' for f in files)))
        if (p["dir"] / "en.md").is_file():
            facts.append(("英語版", '<a href="en.html" lang="en">English</a>'))
            english_page(cfg, p, dst, banner)
        body, math = render(p["body"])
        dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts)
        title = m.get("title", p["slug"])
        (dst / "index.html").write_text(page(
            cfg, f'{title} | {cfg["title"]}',
            f'<nav class="top"><a href="../index.html">{esc(cfg["title"])}</a></nav>\n<main><article>\n<h1>{esc(title)}</h1>\n'
            f'<p class="lead">{esc(m.get("summary", ""))}</p>\n<dl class="facts">{dl}</dl>\n{body}\n</article></main>',
            "../", m.get("summary", ""), math, banner), encoding="utf-8", newline="\n")
        items.append(f'<li><h3><a href="{p["slug"]}/index.html">{esc(title)}</a></h3>'
                     f'<p>{esc(m.get("summary", ""))}</p><p class="meta">{status_html(m)} · {esc(m.get("kind", ""))}'
                     f' · 更新 {esc(m.get("updated", ""))}</p></li>')
    listing = f'<ul class="list">{"".join(items)}</ul>' if items else '<p class="empty">まだ掲載している問題はありません。</p>'
    (out / "index.html").write_text(page(
        cfg, cfg["title"],
        f'<header class="site"><h1>{esc(cfg["title"])}</h1><p>{esc(cfg["description"])}</p><p>{esc(cfg["author"])}</p></header>\n'
        f'<main><p class="notice">{esc(cfg["notice"])}</p>\n<h2>掲載している問題</h2>\n{listing}</main>',
        "", cfg["description"], False, banner), encoding="utf-8", newline="\n")
    print(f"{len(problems)}件のページを作りました。ブラウザで開くファイル：{out / 'index.html'}")


def package(p):
    """原稿、プログラム、データをまとめた ZIP を作る。中身の SHA-256 の一覧も入れる。"""
    files = sorted(f for f in p["dir"].rglob("*") if f.is_file() and f.suffix != ".pyc"
                   and not any(part.startswith(".") for part in f.relative_to(p["dir"]).parts))
    out = ROOT / "release" / f'{p["slug"]}-v{p["meta"]["version"]}.zip'
    out.parent.mkdir(exist_ok=True)
    sums = []
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            name, data = f.relative_to(p["dir"]).as_posix(), f.read_bytes()
            z.writestr(f"{out.stem}/{name}", data)
            sums.append(f"{hashlib.sha256(data).hexdigest()}  {name}\n")
        z.write(ROOT / "LICENSE", f"{out.stem}/LICENSE")
        z.writestr(f"{out.stem}/SHA256SUMS", "".join(sums))
    print(f"{len(files)}個のファイルをまとめました：{out}")


def main(args):
    if len(args) == 2 and args[0] == "new":
        slug = args[1]
        if not SLUG.fullmatch(slug):
            raise SystemExit("名前は my-problem のように、半角の英小文字・数字・ハイフンだけにしてください")
        if any((ROOT / d / slug).exists() for d in ("drafts", "problems")):
            raise SystemExit(f"{slug} はすでにあります")
        shutil.copytree(ROOT / "template", ROOT / "drafts" / slug)
        print(f"下書きを作りました：{ROOT / 'drafts' / slug / 'index.md'}")
    elif args == ["preview"]:
        make(ROOT / "preview", [load(f) for d in ("problems", "drafts") for f in folders(d)], True)
    elif args == ["check"]:
        drafts = [load(f) for f in folders("drafts")]
        if not run_check([load(f) for f in folders("problems")] + drafts):
            raise SystemExit(1)
        print("機械で調べられる項目に問題はありません。内容の正しさは別に確認してください。")
    elif args == ["build"]:
        problems = [load(f) for f in folders("problems")]
        if not run_check(problems):
            raise SystemExit("公開用のファイルは作っていません。上の項目を直してください。")
        make(ROOT / "docs", problems, False)
    elif len(args) == 2 and args[0] == "package":
        folder = ROOT / "problems" / args[1]
        if not folder.is_dir():
            raise SystemExit(f"problems/{args[1]} がありません")
        p = load(folder)
        if not run_check([p]):
            raise SystemExit("ZIP は作っていません。上の項目を直してください。")
        package(p)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    main(sys.argv[1:])

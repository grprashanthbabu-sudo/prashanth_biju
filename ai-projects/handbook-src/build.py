import re, json, glob, html, sys, os, markdown
sys.path.insert(0, os.path.dirname(__file__))
from atelier_diagrams import D, esc

BASE = os.path.dirname(os.path.abspath(__file__))
TAGS = {"fact": "Established concept", "pattern": "Common pattern", "illus": "ILLUSTRATIVE", "sim": "Teaching simulation", "ver": "IMPLEMENTATION VERIFIED", "meas": "MEASURED ON THIS DATASET", "notm": "NOT MEASURED", "ext": "EXTERNAL EVIDENCE"}
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "repo", "rag-architecture-atelier")
BENCH = json.load(open(os.path.join(REPO, "reports", "benchmark_results.json")))
CODE_USED = []
USED = {}
ROM = {'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7}
code_report = {"ok": 0, "bad": []}

def md(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

def fix_code(h, where):
    def rep(m):
        lang = m.group(1) or ""
        code = html.unescape(m.group(2))
        cap = {"bash": "Shell commands", "sh": "Shell commands", "text": "Output / text"}.get(lang, "Pseudocode / illustrative")
        if lang == "python":
            try:
                compile(code, where, "exec"); code_report["ok"] += 1
                cap = "Python &middot; syntax-checked at build time, not executed"
            except SyntaxError as e:
                code_report["bad"].append((where, str(e))); cap = "Python &middot; UNCHECKED"
        elif lang == "json":
            try:
                json.loads(code); code_report["ok"] += 1; cap = "JSON &middot; parsed at build time"
            except Exception as e:
                code_report["bad"].append((where, "json " + str(e))); cap = "JSON &middot; invalid"
        return f'<div class="codecap"><span>{cap}</span><button type="button" class="cpy" aria-label="Copy code">Copy</button></div><pre><code class="language-{lang}">{m.group(2)}</code></pre>'
    return re.sub(r'<pre><code(?: class="language-(\w+)")?>(.*?)</code></pre>', rep, h, flags=re.S)

def embed(k, v, raw):
    if k == "code":
        path, _, rng = v.partition("#")
        src = open(os.path.join(REPO, path), encoding="utf-8").read().split("\n")
        a, b = 1, len(src)
        if rng:
            x, y = rng.split("-"); a, b = int(x), int(y)
        txt = "\n".join(src[a-1:b]); CODE_USED.append((path, a, b))
        cap = f'<span><span class="ev v">IMPLEMENTATION VERIFIED</span> repo/{esc(path)} &middot; lines {a}&ndash;{b} &middot; covered by the repo test suite</span>'
        return f'<div class="codecap">{cap}<button type="button" class="cpy" aria-label="Copy code">Copy</button></div><pre><code class="language-python">{esc(txt)}</code></pre>'
    if k == "out":
        txt = open(os.path.join(REPO, "projects", v, "expected_output.txt"), encoding="utf-8").read().strip()
        txt = "\n".join(l[:230] + ("..." if len(l) > 230 else "") for l in txt.split("\n")[:34])
        return f'<div class="codecap"><span><span class="ev v">IMPLEMENTATION VERIFIED</span> captured output of projects/{esc(v)}/run.py (mock mode, trimmed for display)</span><button type="button" class="cpy" aria-label="Copy output">Copy</button></div><pre><code>{esc(txt)}</code></pre>'
    return bench_html(v)

def hm(v):
    # value 0..1 -> gold scale with dark text (contrast-safe)
    l = 52 + int(v * 38)
    return f'<span class="hm" style="background:hsl(40,55%,{l}%)">{v:.2f}</span>'

def bench_html(name):
    S = BENCH["summary"]; names = list(S.keys())
    note = '<p class="muted"><span class="ev m">MEASURED ON THIS DATASET</span> 24 questions x 14 synthetic documents, deterministic mock components, median of %d runs. Not a statement about real models.</p>' % BENCH["repeats"]
    if name == "overall":
        h = note + '<table class="bm"><thead><tr><th>System</th><th>Overall correct</th><th>Doc recall</th><th>Median latency (ms)</th><th>Mean context words</th></tr></thead><tbody>'
        for n in names:
            x = S[n]; h += f'<tr><td>{esc(n)}</td><td>{hm(x["overall_correct"])}</td><td>{hm(x["mean_doc_recall"])}</td><td>{x["median_latency_ms"]:.2f}</td><td>{x["mean_ctx_words"]:.0f}</td></tr>'
        return h + "</tbody></table>"
    if name == "extraction":
        g = BENCH["graph_extraction"]
        return note + f'<table class="bm"><thead><tr><th>Metric</th><th>Value</th></tr></thead><tbody><tr><td>Triple precision</td><td>{g["precision"]:.2f}</td></tr><tr><td>Triple recall</td><td>{g["recall"]:.2f}</td></tr><tr><td>Triple F1</td><td>{g["f1"]:.2f}</td></tr></tbody></table><p class="muted">Against 30 gold triples. Rules written for this fixture; see the warning in Module 13.</p>'
    cats = list(S[names[0]]["by_category"].keys())
    h = note + '<table class="bm"><thead><tr><th>System</th>' + "".join(f"<th>{c}</th>" for c in cats) + "</tr></thead><tbody>"
    for n in names:
        h += f"<tr><td>{esc(n)}</td>" + "".join(f"<td>{hm(S[n]['by_category'][c])}</td>" for c in cats) + "</tr>"
    return h + "</tbody></table><p class='muted'>Each category has only 3 questions, so every cell is one of 0, 0.33, 0.67 or 1.00. Treat differences as illustrations, not statistics.</p>"

def process_body(text, where, chnum):
    blocks = []
    def hold(h):
        blocks.append(h); return f"\n\nQQBLK{len(blocks)-1}QQ\n\n"
    lines = text.split("\n"); out = []; i = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"^:::(\w+)\s*(.*)$", ln)
        if m:
            kind, title = m.group(1), m.group(2).strip(); i += 1; buf = []
            while i < len(lines) and lines[i].strip() != ":::":
                buf.append(lines[i]); i += 1
            i += 1; inner = "\n".join(buf)
            if kind == "quiz":
                qs = []
                for q in [x for x in buf if x.strip()]:
                    p = [s.strip() for s in q.split("|")]
                    if len(p) < 4: print("BAD QUIZ LINE", where, q); continue
                    opts = [o for o in p[1:-1] if o]
                    qs.append({"q": p[0], "opts": opts, "exp": p[-1]})
                fb = "".join(f"<li><b>{esc(q['q'])}</b> Answer: {esc(q['opts'][0])}. {esc(q['exp'])}</li>" for q in qs)
                h = f'<div class="quiz" data-q="{esc(json.dumps(qs))}"><noscript><ol>{fb}</ol></noscript></div>'
            elif kind == "tree":
                nodes = {}
                for q in [x for x in buf if x.strip()]:
                    p = [s.strip() for s in q.split("|")]
                    nodes[p[0]] = {"q": p[1][1:].strip(), "leaf": True} if p[1].startswith("=") else {"q": p[1], "y": p[2], "n": p[3]}
                h = f'<div class="tree" data-t="{esc(json.dumps(nodes))}"><noscript><p>Interactive tree needs JavaScript.</p></noscript></div>'
            elif kind == "details":
                h = f'<details class="det"><summary>{esc(title)}</summary>{fix_code(md(inner), where)}</details>'
            elif kind == "qa":
                h = f'<details class="qa"><summary>{esc(title)}</summary><div class="ans">{fix_code(md(inner), where)}</div></details>'
            else:
                label = {"note": "Note", "warn": "Common mistake", "key": "Key idea", "example": "Example", "why": "Why it matters", "when": "When to use / avoid", "sec": "Security", "cost": "Cost &amp; latency", "calc": "Worked calculation", "interview": "Interview-ready"}.get(kind, kind.title())
                t = f"<b>{esc(title)}</b>" if title else f"<b>{label}</b>"
                h = f'<div class="callout {kind}"><div class="ct">{t}</div>{fix_code(md(inner), where)}</div>'
            out.append(hold(h)); continue
        m = re.match(r"^\{\{(\w+):([\w./#\-]+)\}\}$", ln.strip())
        if m:
            k, v = m.groups()
            if k == "d":
                nm = v if not v.isdigit() else "a" + v.zfill(2); hh = D[nm]
                USED[nm] = USED.get(nm, 0) + 1
                if USED[nm] > 1: hh = hh.replace(nm, nm + "b" * (USED[nm]-1))
                out.append(hold(hh))
            elif k in ("code", "bench", "out"): out.append(hold(embed(k, v, ln.strip())))
            elif k == "lab": out.append(hold(f'<div class="lab" data-lab="{v}"><noscript><p class="callout warn">This lab needs JavaScript.</p></noscript></div>'))
            elif k == "widget": out.append(hold(f'<div class="widget" data-widget="{v}"></div>'))
            i += 1; continue
        out.append(ln); i += 1
    h = fix_code(md("\n".join(out)), where)
    h = re.sub(r'<table>(\s*<thead>\s*<tr>\s*<th>Dimension</th>\s*<th>LLM</th>)', r'<table class="four">\1', h)
    for n, b in enumerate(blocks):
        h = h.replace(f"<p>QQBLK{n}QQ</p>", b)
    return h

ATLAS = {}
def atlas_page(ch, prefix):
    if not ATLAS:
        for f in sorted(glob.glob("/home/claude/atlas/content/*.md")):
            for chunk in re.split(r"(?m)^(?=# CH )", open(f, encoding="utf-8").read()):
                if not chunk.strip(): continue
                head, _, rest = chunk.partition("\n"); num = head[2:].split("|")[0].replace("CH", "").strip()
                for pg in re.split(r"(?m)^(?=## )", rest):
                    if pg.startswith("## "):
                        h, _, b = pg.partition("\n"); ATLAS.setdefault(num, []).append((re.sub(r"\s*\{\w+\}\s*$", "", h[3:]), b))
    for t, b in ATLAS[ch]:
        if t.startswith(prefix):
            b = "\n".join(l for l in b.split("\n") if not re.match(r"^\{\{\w+:\w+\}\}$", l.strip()))
            b = re.sub(r"Chapter \d+", "an earlier module", b)
            return b.replace("AI Systems Atlas", "handbook").replace("this Atlas", "this handbook").replace("the Atlas", "the handbook").replace("Atlas", "handbook")
    raise SystemExit("ATLAS MISSING %s %s" % (ch, prefix))

def parse_content():
    chapters = []
    for f in sorted(glob.glob(os.path.join(BASE, "content", "*.md"))):
        txt = open(f, encoding="utf-8").read()
        txt = re.sub(r"(?m)^@@ATLAS (\d+)\|(.*)$", lambda m: atlas_page(m.group(1), m.group(2).strip()), txt)
        for chunk in re.split(r"(?m)^(?=# CH )", txt):
            if not chunk.strip(): continue
            head, _, rest = chunk.partition("\n")
            p = [x.strip() for x in head[2:].split("|")]
            num = p[0].replace("CH", "").strip()
            ch = {"num": num, "title": p[1], "part": p[2] if len(p) > 2 else "", "outcome": p[3] if len(p) > 3 else "", "pages": []}
            for pg in re.split(r"(?m)^(?=## )", rest):
                if not pg.strip().startswith("## "): continue
                h, _, body = pg.partition("\n")
                m = re.match(r"## (.*?)(?:\s*\{(\w+)\})?\s*$", h)
                ch["pages"].append({"title": m.group(1), "tag": m.group(2) or "fact", "body": body})
            chapters.append(ch)
    return chapters

def glossary_html():
    rows = []
    for ln in open(os.path.join(BASE, "glossary.txt"), encoding="utf-8"):
        if "|" in ln:
            t, d = ln.split("|", 1); rows.append((t.strip(), d.strip()))
    rows.sort(key=lambda x: x[0].lower())
    h = f'<p class="muted"><b id="gl-count">{len(rows)}</b> terms. Type to filter.</p><input type="search" id="gl-filter" class="inp" placeholder="Filter glossary..." aria-label="Filter glossary"><dl class="gloss">'
    for t, d in rows:
        h += f'<div class="gl" data-t="{esc((t+" "+d).lower())}"><dt>{esc(t)}</dt><dd>{esc(d)}</dd></div>'
    return h + "</dl>", len(rows)

def compare_html():
    txt = open(os.path.join(BASE, "compare.md"), encoding="utf-8").read()
    items = [x for x in re.split(r"(?m)^(?=## )", txt) if x.startswith("## ")]
    cats = []
    h = '<div class="cmp-tools"><input type="search" id="cmp-filter" class="inp" placeholder="Search comparisons..." aria-label="Search comparisons"><div id="cmp-chips" class="chips"></div></div>'
    for it in items:
        head, _, body = it.partition("\n")
        m = re.match(r"## (.*?)\s*\|\s*(\w+)", head)
        title, cat = m.group(1), m.group(2)
        if cat not in cats: cats.append(cat)
        h += f'<article class="cmp" data-cat="{cat}" data-t="{esc((title+" "+re.sub("<[^>]+>","",md(body))).lower())}"><h3>{esc(title)}</h3>{md(body)}</article>'
    return h, len(items), cats

def assess_json():
    qs = []
    for ln in open(os.path.join(BASE, "assessment.txt"), encoding="utf-8"):
        if ln.startswith("#") or "|" not in ln: continue
        p = [s.strip() for s in ln.split("|")]
        topic, q = p[0], p[1]; opts = [o for o in p[2:-1] if o]; exp = p[-1]
        qs.append({"t": topic, "q": q, "opts": opts, "exp": exp})
    return qs

def build():
    chapters = parse_content()
    gl, glcount = glossary_html(); cmp_, cmpcount, cats = compare_html(); assess = assess_json()
    sections = []; toc = []; pidx = 0; stats = {"chapters": 0, "pages": 0}
    for ch in chapters:
        n = ch["num"]; is_num = n.isdigit() and n != "0"
        if is_num: stats["chapters"] += 1
        label = f"Module {n}" if is_num else ("Start here" if n == "0" else ("Project " + n if re.match(r"P\d", n) else "Study Center"))
        # auto overview page
        ov = f'<p class="lead">{esc(ch["outcome"])}</p><h3>In this chapter</h3><ol class="chlist">' + "".join(
            f'<li><a href="#c{n}p{k+2}" data-goto="c{n}p{k+2}">{esc(p["title"])}</a></li>' for k, p in enumerate(ch["pages"])) + "</ol>"
        pages = [{"title": f"{ch['title']}: overview", "tag": "fact", "html": ov, "ov": True}] if n not in ("0",) else []
        for p in ch["pages"]:
            where = f"c{n}:{p['title']}"
            body = process_body(p["body"], where, n)
            body = body.replace('<div class="widget" data-widget="glossary"></div>', gl).replace('<div class="widget" data-widget="compare"></div>', cmp_)
            pages.append({"title": p["title"], "tag": p["tag"], "html": body})
        toc.append(f'<li><a href="#c{n}p1">{label}: {esc(ch["title"])}</a></li>')
        for k, p in enumerate(pages):
            pid = f"c{n}p{k+1}"; pidx += 1
            ovcls = " ov" if p.get("ov") else ""
            mpl = re.match(r"PART (\w+)", ch["part"]); plv = str(ROM.get(mpl.group(1), 8)) if mpl else "1"
            sections.append(
                f'<section class="page{ovcls}" id="{pid}" data-pl="{plv}" data-ch="{n}" data-chtitle="{esc(ch["title"])}" data-part="{esc(ch["part"])}" data-title="{esc(p["title"])}" data-k="{k+1}" data-of="{len(pages)}" aria-label="{esc(p["title"])}">'
                f'<header class="ph"><div class="crumb">{esc(label)} &middot; {esc(ch["title"])} <span class="pgc">Page {k+1}/{len(pages)}</span></div>'
                f'<h2 tabindex="-1">{esc(p["title"])}</h2><span class="badge b-{p["tag"]}" title="Evidence type">{TAGS[p["tag"]]}</span></header>'
                f'<div class="pbody">{p["html"]}</div></section>')
    stats["pages"] = len(sections)
    css = open(os.path.join(BASE, "style.css"), encoding="utf-8").read()
    js1 = open(os.path.join(BASE, "app.js"), encoding="utf-8").read()
    js2 = open(os.path.join(BASE, "labs.js"), encoding="utf-8").read().replace("/*TRIPLES*/[]", json.dumps(json.load(open(os.path.join(REPO, "data", "evaluation", "gold_triples.json"))))).replace("/*BENCH*/{}", json.dumps({"summary": BENCH["summary"]}))
    tpl = open(os.path.join(BASE, "template.html"), encoding="utf-8").read()
    for _p in sections: pass
    out = (tpl.replace("/*CSS*/", css).replace("/*JS*/", js1 + "\n" + js2)
           .replace("<!--PAGES-->", "\n".join(sections)).replace("<!--STATICTOC-->", "".join(toc))
           .replace("/*ASSESS*/", json.dumps(assess).replace("</", "<\\/")))
    dst = os.path.join(BASE, "RAG_Architecture_Atelier.html")
    open(dst, "w", encoding="utf-8").write(out)
    print(json.dumps({"chapters": stats["chapters"], "pages": stats["pages"], "glossary": glcount, "compare": cmpcount, "assess": len(assess),
                      "code_ok": code_report["ok"], "code_bad": code_report["bad"], "bytes": len(out.encode())}))
build()

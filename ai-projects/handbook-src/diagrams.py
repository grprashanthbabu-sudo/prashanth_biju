# Diagram engine + the diagrams of The Four Pillars of Modern AI (original inline SVG).
import html, math

def esc(s): return html.escape(s, quote=True)

def _wrap(did, num, title, svg, legend, note, seq, hint="Click or focus a component to read what it does."):
    leg = ""
    if legend:
        leg = '<div class="legend">' + "".join(f'<span><i class="sw {c}"></i>{esc(t)}</span>' for c, t in legend) + "</div>"
    play = ""
    if seq:
        play = f'<div class="dg-tools"><button type="button" class="btn dg-play">&#9654; Play sequence</button><button type="button" class="btn ghost dg-reset">Reset</button></div>'
    return (f'<figure class="dg" id="{did}" data-seq="{",".join(seq)}">'
            f'<figcaption><b>Diagram {num}</b> &mdash; {esc(title)}</figcaption>{play}'
            f'<div class="dg-svg">{svg}</div>'
            f'<div class="dg-info" aria-live="polite">{esc(hint)}</div>{leg}'
            f'<p class="dg-note">{esc(note)}</p></figure>')

def _lines(label, x, y, w, h, cls=""):
    ls = label.split("\n"); lh = 15; y0 = y + h/2 - (len(ls)-1)*lh/2 + 5
    out = ""
    for i, l in enumerate(ls):
        wt = ' font-weight="700"' if i == 0 else ' class="sub"'
        out += f'<text x="{x+w/2:.1f}" y="{y0+i*lh:.1f}" text-anchor="middle"{wt}>{esc(l)}</text>'
    return out

def node(nid, x, y, w, h, label, cls="l", info=""):
    return (f'<g class="nd {cls}" tabindex="0" role="button" data-id="{nid}" data-info="{esc(info)}" aria-label="{esc(label.replace(chr(10)," - "))}">'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="10"/>{_lines(label,x,y,w,h)}</g>')

def flow(num, did, title, nodes, edges, groups=(), bw=150, bh=52, gx=40, gy=44, legend=(), note="", seq=(), padx=18, extra=""):
    top = 40 if groups else 18
    pos = {}
    for n in nodes:
        nid, c, r = n[0], n[1], n[2]
        pos[nid] = (padx + c*(bw+gx), top + r*(bh+gy))
    maxc = max(n[1] for n in nodes); maxr = max(n[2] for n in nodes)
    W = int(padx*2 + maxc*(bw+gx) + bw); H = int(top + maxr*(bh+gy) + bh + 24)
    body = ""
    for g in groups:  # label,c0,r0,c1,r1
        lab, c0, r0, c1, r1 = g
        x = padx + c0*(bw+gx) - 12; y = top + r0*(bh+gy) - 30
        w = (c1-c0)*(bw+gx) + bw + 24; h = (r1-r0)*(bh+gy) + bh + 42
        body += f'<rect class="grp" x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/><text class="grplab" x="{x+12}" y="{y+18}">{esc(lab)}</text>'
    ed = ""
    for e in edges:
        a, b = e[0], e[1]; lab = e[2] if len(e) > 2 else ""; sty = e[3] if len(e) > 3 else ""
        ax, ay = pos[a]; bx, by = pos[b]
        acx, acy, bcx, bcy = ax+bw/2, ay+bh/2, bx+bw/2, by+bh/2
        cls = "ed dash" if sty == "dash" else "ed"
        if sty in ("arc", "arcb"):
            sgn = -1 if sty == "arc" else 1
            y1 = ay if sty == "arc" else ay+bh; y2 = by if sty == "arc" else by+bh
            ym = (y1 if sty == "arc" else y1) + sgn*34
            d = f"M{acx:.1f},{y1:.1f} C{acx:.1f},{ym:.1f} {bcx:.1f},{ym:.1f} {bcx:.1f},{y2:.1f}"
            lx, ly = (acx+bcx)/2, ym + (-4 if sty == "arc" else 12)
            cls = "ed dash"
        elif abs(acy-bcy) < 2:
            if bcx > acx: d = f"M{ax+bw:.1f},{acy:.1f} L{bx-2:.1f},{bcy:.1f}"
            else: d = f"M{ax:.1f},{acy:.1f} L{bx+bw+2:.1f},{bcy:.1f}"
            lx, ly = (acx+bcx)/2, acy-8
        elif abs(acx-bcx) < 2:
            if bcy > acy: d = f"M{acx:.1f},{ay+bh:.1f} L{bcx:.1f},{by-2:.1f}"
            else: d = f"M{acx:.1f},{ay:.1f} L{bcx:.1f},{by+bh+2:.1f}"
            lx, ly = acx+6, (acy+bcy)/2+4
        else:
            if bcy > acy:
                ym = ay+bh+(by-ay-bh)/2
                d = f"M{acx:.1f},{ay+bh:.1f} L{acx:.1f},{ym:.1f} L{bcx:.1f},{ym:.1f} L{bcx:.1f},{by-2:.1f}"
            else:
                ym = by+bh+(ay-by-bh)/2
                d = f"M{acx:.1f},{ay:.1f} L{acx:.1f},{ym:.1f} L{bcx:.1f},{ym:.1f} L{bcx:.1f},{by+bh+2:.1f}"
            lx, ly = (acx+bcx)/2, ym-5
        ed += f'<path class="{cls}" d="{d}" marker-end="url(#ah-{did})"/>'
        if lab: ed += f'<text class="elab" x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle">{esc(lab)}</text>'
    nd = "".join(node(n[0], pos[n[0]][0], pos[n[0]][1], bw, bh, n[3], n[4], n[5] if len(n) > 5 else "") for n in nodes)
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">'
           f'<defs><marker id="ah-{did}" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" class="ahead"/></marker></defs>'
           f'{body}{ed}{nd}{extra}</svg>')
    return _wrap(did, num, title, svg, legend, note, list(seq))

def raw(num, did, title, W, H, inner, legend=(), note="", seq=(), hint="Click or focus a component to read what it does."):
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">'
           f'<defs><marker id="ah-{did}" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" class="ahead"/></marker></defs>{inner}</svg>')
    return _wrap(did, num, title, svg, legend, note, list(seq), hint)

D = {}
LG = [("p", "Core model / data"), ("c", "Retrieval / knowledge"), ("g", "Output / success"), ("o", "Control / decision"), ("r", "Risk / failure"), ("l", "Supporting step")]

# 1 AI ecosystem hierarchy (nested)
def d01():
    s = ""
    layers = [("ai", 10, 10, 560, 330, "Artificial Intelligence (AI)", "l", "Any technique that lets machines perform tasks associated with human intelligence: rules, search, planning, learning."),
              ("ml", 40, 60, 500, 270, "Machine Learning (ML)", "l", "Systems that learn patterns from data instead of following only hand-written rules."),
              ("dl", 70, 108, 440, 210, "Deep Learning (DL)", "l", "ML using many-layered neural networks that learn their own features."),
              ("gen", 100, 156, 380, 150, "Generative AI", "c", "Models that generate new content (text, images, audio, code) by learning data distributions."),
              ("llm", 135, 205, 310, 80, "Large Language Models (LLMs)", "p", "Transformer-based generative models trained on huge text corpora to predict the next token.")]
    for i, x, y, w, h, lab, cls, info in layers:
        s += (f'<g class="nd {cls}" tabindex="0" role="button" data-id="{i}" data-info="{esc(info)}" aria-label="{esc(lab)}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/>'
              f'<text x="{x+16}" y="{y+24}" font-weight="700">{esc(lab)}</text></g>')
    apps = [("rag", 610, 40, "RAG\n(retrieval + LLM)", "c", "A design pattern: retrieve external knowledge and place it in the LLM's prompt so answers are grounded. RAG is not a model."),
            ("agent", 610, 130, "AI Agent\n(LLM + tools + loop)", "a", "A system that pursues a goal by observing, deciding, calling tools and checking results. An agent is a system, not necessarily a separate model."),
            ("agentic", 610, 220, "Agentic AI\n(planning + coordination)", "y", "A system-design approach in which AI plans, acts, gets feedback and adapts, often using one or more agents plus governance.")]
    for i, x, y, lab, cls, info in apps:
        s += node(i, x, y, 190, 62, lab, cls, info)
        s += f'<path class="ed" d="M445,245 C520,245 540,{y+31} {x-2},{y+31}" marker-end="url(#ah-d01)"/>'
    s += '<text class="elab" x="705" y="25" text-anchor="middle">Built on top of LLMs</text>'
    return raw(1, "d01", "AI ecosystem hierarchy", 820, 350, s, [("l", "Broad field"), ("c", "RAG: knowledge pattern"), ("p", "LLM: language model"), ("a", "AI agent: system"), ("y", "Agentic AI: design approach")],
               "Nested boxes show containment (an LLM is a kind of generative model, which is deep learning, which is ML, which is AI). The right column shows application patterns built on LLMs; they are not inside the model.")
D["d01"] = d01()

D["d02"] = flow(2, "d02", "From machine learning to LLMs and agents (illustrative timeline)", [
    ("a", 0, 0, "Rule-based AI\n~1950s-1980s", "l", "Hand-written rules and search. Transparent but brittle: every case must be anticipated."),
    ("b", 1, 0, "Classical ML\n~1990s-2000s", "l", "Learns from labelled data with engineered features (e.g. SVMs, decision trees)."),
    ("c", 2, 0, "Deep learning\n~2012 onward", "p", "Deep neural networks learn features automatically; image recognition breakthroughs around 2012."),
    ("d", 3, 0, "Sequence models\nRNN / LSTM", "p", "Process text token by token with a recurrent state; hard to parallelise, weak on long-range context."),
    ("e", 0, 1, "Transformer\n2017", "p", "Attention-based architecture ('Attention Is All You Need', 2017) enabling parallel training and long-range context."),
    ("f", 1, 1, "Pretrained LLMs\n~2018-2020", "p", "Scaling pretraining on huge text corpora produced general-purpose language models."),
    ("g", 2, 1, "Instruction-tuned\nassistants", "c", "Instruction tuning and preference optimisation made models follow requests and converse."),
    ("h", 3, 1, "Tool-using agents,\nRAG, agentic systems", "g", "Models connected to retrieval, tools and loops became applications that act, not just answer."),
], [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "g"), ("g", "h")], legend=[("l", "Earlier eras"), ("p", "Neural / LLM era"), ("c", "Alignment era"), ("g", "Application era")],
    note="Dates are approximate and illustrative; eras overlap and no single year starts an era.", seq=["a","b","c","d","e","f","g","h"])

D["d03"] = flow(3, "d03", "Tokenisation flow", [
    ("t", 0, 0, "Raw text\n\"Unbelievable!\"", "l", "The input string as typed by the user."),
    ("n", 1, 0, "Normalise\n(optional)", "l", "Some tokenizers normalise Unicode or whitespace first."),
    ("s", 2, 0, "Split into tokens\n(e.g. BPE)", "p", "A learned vocabulary splits text into sub-word pieces such as 'Un', 'believ', 'able', '!'. Different tokenizers split differently."),
    ("i", 3, 0, "Token IDs\n[4821, 912, ...]", "p", "Each token maps to an integer ID in the vocabulary. The IDs here are made up."),
    ("e", 2, 1, "Embedding lookup\nID -> vector", "c", "Each ID selects a row of the embedding matrix: a learned vector of numbers."),
    ("m", 3, 1, "Vectors enter\nthe Transformer", "g", "The model never sees raw text, only these vectors (plus position information)."),
], [("t", "n"), ("n", "s"), ("s", "i"), ("i", "e"), ("e", "m", "", "")], note="Token boundaries and IDs shown are illustrative; real tokenizers differ in vocabulary and splits.", seq=["t","n","s","i","e","m"])

def d04():
    pts = [("cat", 90, 90, "p"), ("dog", 130, 130, "p"), ("lion", 70, 150, "p"), ("loan", 430, 70, "c"), ("bank", 470, 110, "c"), ("credit", 410, 130, "c"),
           ("car", 250, 250, "g"), ("truck", 300, 280, "g"), ("train", 210, 290, "g")]
    s = '<rect class="plot" x="20" y="20" width="560" height="330" rx="10"/><text class="elab" x="300" y="368" text-anchor="middle">Dimension 1 (of many, reduced to 2 for display)</text>'
    for lab, x, y, c in pts:
        s += f'<g class="nd {c}" tabindex="0" role="button" data-id="{lab}" data-info="\'{lab}\' is a point in embedding space. Words used in similar contexts end up close together; the axes themselves have no human-readable meaning." aria-label="{lab}"><circle cx="{x}" cy="{y}" r="9"/><text x="{x+13}" y="{y+5}">{lab}</text></g>'
    s += '<g class="nd o" tabindex="0" role="button" data-id="q" data-info="A query embedded with the same model lands near semantically related items. Retrieval returns the nearest neighbours (here: bank, loan, credit)." aria-label="query"><circle cx="440" cy="220" r="9"/><text x="453" y="225">query: &quot;mortgage rates&quot;</text></g>'
    s += '<path class="ed dash" d="M440,220 L465,118"/><path class="ed dash" d="M440,220 L432,78"/><path class="ed dash" d="M440,220 L412,138"/><circle cx="440" cy="220" r="86" fill="none" class="ed dash"/>'
    return raw(4, "d04", "Embedding space (illustrative 2-D projection)", 600, 380, s, [("p", "Animals"), ("c", "Finance"), ("g", "Vehicles"), ("o", "Query")],
               "Real embeddings have hundreds or thousands of dimensions. This 2-D picture is a teaching simplification; positions are invented, not computed.")
D["d04"] = d04()

D["d05"] = flow(5, "d05", "Decoder-only Transformer (one block repeated N times)", [
    ("in", 0, 0, "Input tokens\n(token IDs)", "l", "Integer IDs produced by the tokenizer."),
    ("emb", 0, 1, "Token embeddings\n+ position info", "c", "ID -> vector lookup, plus positional information (learned, sinusoidal or rotary/RoPE) so order is known."),
    ("ln1", 0, 2, "LayerNorm", "l", "Normalises activations to stabilise training. Many modern models normalise before each sub-layer (pre-norm)."),
    ("att", 0, 3, "Masked multi-head\nself-attention", "p", "Each token mixes information from earlier tokens via Query/Key/Value attention. The causal mask hides future tokens."),
    ("add1", 1, 3, "Add (residual)", "o", "Adds the sub-layer input back to its output, giving gradients a direct path and preserving information."),
    ("ln2", 1, 2, "LayerNorm", "l", "Second normalisation before the feed-forward network."),
    ("ffn", 1, 1, "Feed-forward\nnetwork (MLP)", "p", "A per-token two-layer network that transforms each position independently; holds much of the model's parameters."),
    ("add2", 1, 0, "Add (residual)", "o", "Second residual connection. The block repeats N times (dozens in large models)."),
    ("fin", 2, 0, "Final norm +\nLinear layer", "c", "Projects each position's vector to one score (logit) per vocabulary token."),
    ("log", 2, 1, "Logits", "p", "Raw, unnormalised scores for every token in the vocabulary."),
    ("sm", 2, 2, "Softmax\n(+ temperature)", "o", "Turns logits into a probability distribution that sums to 1."),
    ("out", 2, 3, "Sample next token\n-> append -> repeat", "g", "A decoding strategy (greedy, top-k, top-p, temperature) picks the next token; it is appended and the loop continues."),
], [("in", "emb"), ("emb", "ln1"), ("ln1", "att"), ("att", "add1"), ("add1", "ln2"), ("ln2", "ffn"), ("ffn", "add2"), ("add2", "fin"), ("fin", "log"), ("log", "sm"), ("sm", "out")],
    legend=[("l", "Normalisation / input"), ("c", "Embedding / projection"), ("p", "Learned computation"), ("o", "Residual / probability"), ("g", "Output")],
    note="Simplified decoder-only layout (GPT-style). Real implementations add details such as attention heads, grouped-query attention and different norm placement.", seq=["in","emb","ln1","att","add1","ln2","ffn","add2","fin","log","sm","out"], bw=170)

D["d06"] = flow(6, "d06", "Scaled dot-product attention", [
    ("x", 0, 1, "Token vectors X", "c", "One row per token in the sequence."),
    ("q", 1, 0, "Q = X Wq\n(what I look for)", "p", "Query: describes what each token is searching for."),
    ("k", 1, 1, "K = X Wk\n(what I offer)", "p", "Key: describes what each token contains, to be matched against queries."),
    ("v", 1, 2, "V = X Wv\n(what I pass on)", "p", "Value: the information that is actually mixed into the output."),
    ("s", 2, 0, "Scores\nQ Kt / sqrt(dk)", "o", "Dot products measure query-key match; dividing by sqrt(dk) keeps values in a range where softmax is well-behaved."),
    ("m", 3, 0, "Causal mask\n(decoder)", "r", "Sets scores for future positions to minus infinity so a token cannot see what comes after it."),
    ("w", 3, 1, "Softmax ->\nweights", "o", "Each row becomes non-negative weights summing to 1."),
    ("o", 3, 2, "Weighted sum\nof V = output", "g", "Output for each token is the weight-averaged Values. Multi-head attention runs several of these in parallel and concatenates results."),
], [("x", "q"), ("x", "k"), ("x", "v"), ("q", "s"), ("k", "s"), ("s", "m"), ("m", "w"), ("w", "o"), ("v", "o")], bw=160,
    legend=[("c", "Input"), ("p", "Projection"), ("o", "Computation"), ("r", "Mask"), ("g", "Output")], note="dk is the dimension of the key vectors. See Chapter 3 for a worked numerical example.", seq=["x","q","k","v","s","m","w","o"])

D["d07"] = flow(7, "d07", "LLM inference lifecycle", [
    ("p", 0, 0, "Prompt text", "l", "System instructions, conversation and user message, concatenated."),
    ("t", 1, 0, "Tokenise", "l", "Prompt becomes token IDs."),
    ("pf", 2, 0, "Prefill\n(process whole prompt)", "p", "All prompt tokens are processed in parallel; keys and values are stored in the KV cache. This phase largely sets time-to-first-token."),
    ("lg", 3, 0, "Logits for\nlast position", "p", "The model scores every vocabulary token as the possible next token."),
    ("sa", 3, 1, "Sample token\n(temperature, top-p)", "o", "A decoding rule picks one token."),
    ("ap", 2, 1, "Append + reuse\nKV cache", "c", "The new token is appended; earlier keys/values are reused so only the new token needs full computation."),
    ("st", 1, 1, "Stop? EOS token or\nmax length", "o", "Generation ends on an end-of-sequence token, a stop string or a length limit."),
    ("dt", 0, 1, "Detokenise ->\nstream text", "g", "Tokens are converted back to text and usually streamed to the user."),
], [("p", "t"), ("t", "pf"), ("pf", "lg"), ("lg", "sa"), ("sa", "ap"), ("ap", "st", "continue"), ("st", "dt", "stop"), ("ap", "pf", "decode loop", "arc")],
    legend=[("l", "Text handling"), ("p", "Model compute"), ("o", "Decision"), ("c", "Cache"), ("g", "Output")], note="Each loop iteration produces exactly one new token (autoregressive decoding). Latency grows with output length.", seq=["p","t","pf","lg","sa","ap","st","dt"])

D["d08"] = flow(8, "d08", "Standalone LLM application", [
    ("u", 0, 0, "User", "l", "Asks a question or gives a task."),
    ("a", 1, 0, "Application\n(UI + backend)", "l", "Collects the input, applies safety and formatting rules."),
    ("pb", 2, 0, "Prompt builder\nsystem + user text", "o", "Builds the prompt. The only knowledge besides model weights is what is placed here."),
    ("m", 3, 0, "LLM\n(model weights)", "p", "Generates text from patterns learned in training plus the supplied prompt. Knowledge is frozen at the training cutoff."),
    ("r", 3, 1, "Response", "g", "Fluent output; not guaranteed correct or current."),
    ("x", 1, 1, "Not available:\nprivate data, live data", "r", "Without retrieval or tools the model cannot see your documents or today's information."),
], [("u", "a"), ("a", "pb"), ("pb", "m"), ("m", "r"), ("r", "a", "", "dash")], legend=[("l", "Application"), ("o", "Control"), ("p", "Model"), ("g", "Output"), ("r", "Gap")],
    note="Everything the model 'knows' comes from its parameters (learned in training) and the prompt for this request.", seq=["u","a","pb","m","r"])

D["d09"] = flow(9, "d09", "RAG architecture: ingestion path and query path", [
    ("d", 0, 0, "Documents", "l", "PDFs, wikis, tickets, database exports."),
    ("ing", 1, 0, "Ingestion +\nchunking", "c", "Parse, clean and split documents into passages with metadata."),
    ("emb", 2, 0, "Embedding\nmodel", "c", "Converts each chunk to a vector."),
    ("vi", 3, 0, "Vector index\n(+ keyword index)", "c", "Stores vectors and metadata for fast similarity search."),
    ("q", 0, 2, "User query", "l", "The user's question."),
    ("qp", 1, 2, "Query processing", "o", "Rewrite, expand or classify the query; apply access filters."),
    ("ret", 2, 2, "Retrieval\n(+ rerank)", "c", "Finds the most relevant chunks for the query."),
    ("ctx", 3, 2, "Context assembly\n+ prompt", "o", "Places the best chunks in the prompt with instructions to answer only from them."),
    ("llm", 3, 3, "LLM", "p", "Writes an answer using the supplied context."),
    ("ans", 2, 3, "Grounded answer\n+ sources", "g", "Answer with citations back to retrieved chunks."),
], [("d", "ing"), ("ing", "emb"), ("emb", "vi"), ("q", "qp"), ("qp", "ret"), ("ret", "ctx"), ("ctx", "llm"), ("llm", "ans"), ("vi", "ret", "similar chunks", "")],
    groups=[("Offline / background: ingestion", 0, 0, 3, 0), ("Online: answering a query", 0, 2, 3, 3)], legend=[("l", "Input"), ("c", "Knowledge pipeline"), ("o", "Control"), ("p", "Model"), ("g", "Output")],
    note="The index is built ahead of time and updated independently of the model. Quality depends on every stage, not only on the LLM.", seq=["d","ing","emb","vi","q","qp","ret","ctx","llm","ans"])

D["d10"] = flow(10, "d10", "RAG ingestion pipeline", [
    ("s", 0, 0, "Sources\nPDF/DOCX/HTML/CSV", "l", "Where knowledge lives."),
    ("l", 1, 0, "Load + extract text", "l", "Parsers extract text and structure; scanned PDFs may need OCR."),
    ("c", 2, 0, "Clean + normalise", "l", "Remove boilerplate, fix encodings, de-duplicate."),
    ("ch", 3, 0, "Chunk (+ overlap)", "c", "Split into passages of useful size; overlap protects sentences cut at boundaries."),
    ("md", 3, 1, "Attach metadata\nsource, ACL, date", "o", "Metadata enables filtering, citations and permission-aware retrieval."),
    ("e", 2, 1, "Embed chunks", "c", "Embedding model converts each chunk to a vector."),
    ("v", 1, 1, "Write to vector\nindex + keyword index", "c", "Vectors and metadata are stored for search."),
    ("u", 0, 1, "Re-index on change", "g", "Changed or deleted source documents must update or remove their chunks."),
], [("s", "l"), ("l", "c"), ("c", "ch"), ("ch", "md"), ("md", "e"), ("e", "v"), ("v", "u"), ("u", "s", "refresh", "arc")], legend=[("l", "Preparation"), ("c", "Index building"), ("o", "Metadata"), ("g", "Maintenance")],
    note="Most RAG failures originate here: bad extraction, bad chunking or stale content cannot be fixed by a better LLM.", seq=["s","l","c","ch","md","e","v","u"])

D["d11"] = flow(11, "d11", "Retrieval pipeline", [
    ("q", 0, 0, "User query", "l", "The question as asked."),
    ("rw", 1, 0, "Rewrite /\nexpand query", "o", "Optional: resolve pronouns, add context, split into sub-questions."),
    ("em", 2, 0, "Embed query", "c", "Use the same embedding model that indexed the chunks."),
    ("se", 3, 0, "Search top-N\n(ANN + filters)", "c", "Approximate nearest-neighbour search with metadata and permission filters."),
    ("rr", 3, 1, "Rerank\n(cross-encoder)", "o", "A slower, more accurate model reorders the candidate list."),
    ("tk", 2, 1, "Keep top-K", "c", "Only the best K chunks fit the context budget."),
    ("ca", 1, 1, "Assemble context\n+ citations", "o", "Order, de-duplicate and label chunks."),
    ("ll", 0, 1, "LLM generates\ngrounded answer", "p", "Answer from supplied context; abstain if context is insufficient."),
], [("q", "rw"), ("rw", "em"), ("em", "se"), ("se", "rr"), ("rr", "tk"), ("tk", "ca"), ("ca", "ll")], legend=[("l", "Input"), ("o", "Control"), ("c", "Retrieval"), ("p", "Model")],
    note="N (candidates) is larger than K (final context chunks); a typical illustrative setting is N = 50 and K = 5.", seq=["q","rw","em","se","rr","tk","ca","ll"])

D["d12"] = flow(12, "d12", "Dense vs sparse retrieval", [
    ("dq", 0, 0, "Query -> embedding\nvector", "c", "Meaning is encoded as a vector."),
    ("di", 1, 0, "Vector index\n(ANN: HNSW/IVF)", "c", "Finds nearest vectors by cosine or dot product."),
    ("dr", 2, 0, "Semantic matches\n'car' ~ 'automobile'", "g", "Strength: paraphrases, synonyms. Weakness: exact IDs, rare terms, numbers."),
    ("sq", 0, 1, "Query -> tokens\n(terms)", "p", "Text is split into terms."),
    ("si", 1, 1, "Inverted index\n+ BM25 scoring", "p", "Maps each term to documents containing it; BM25 weights rare terms and normalises length."),
    ("sr", 2, 1, "Lexical matches\nexact words / IDs", "g", "Strength: exact identifiers, error codes, names. Weakness: no understanding of synonyms."),
], [("dq", "di"), ("di", "dr"), ("sq", "si"), ("si", "sr")], groups=[("Dense (embedding) retrieval", 0, 0, 2, 0), ("Sparse (keyword) retrieval", 0, 1, 2, 1)],
    legend=[("c", "Dense"), ("p", "Sparse"), ("g", "Result")], note="They fail in different ways, which is why hybrid retrieval often outperforms either alone.", seq=["dq","di","dr","sq","si","sr"], gy=60)

D["d13"] = flow(13, "d13", "Hybrid retrieval architecture", [
    ("q", 0, 1, "Query", "l", "The user's query."),
    ("d", 1, 0, "Dense search\ntop-N", "c", "Semantic candidates."),
    ("s", 1, 2, "Sparse (BM25)\ntop-N", "p", "Lexical candidates."),
    ("f", 2, 1, "Fusion\n(RRF or weighted)", "o", "Reciprocal Rank Fusion scores each document by sum of 1/(k + rank) across lists, avoiding score-scale mismatch."),
    ("r", 3, 1, "Rerank", "o", "Cross-encoder reorders the fused list."),
    ("k", 4, 1, "Top-K to LLM", "g", "Final context chunks."),
], [("q", "d"), ("q", "s"), ("d", "f"), ("s", "f"), ("f", "r"), ("r", "k")], legend=[("c", "Dense"), ("p", "Sparse"), ("o", "Combine / reorder"), ("g", "Output")],
    note="Dense and sparse scores are on different scales, so rank-based fusion (RRF) is a common, robust choice.", seq=["q","d","s","f","r","k"], bw=140)

D["d14"] = flow(14, "d14", "RAG vs fine-tuning: what changes when knowledge changes", [
    ("r1", 0, 0, "New / changed\ndocument", "l", "A policy is updated."),
    ("r2", 1, 0, "Re-index chunks", "c", "Only the affected chunks are re-embedded."),
    ("r3", 2, 0, "Model unchanged,\nanswers use new text", "g", "Knowledge updates in minutes without training. Behaviour and style of the model do not change."),
    ("f1", 0, 1, "New training\nexamples", "l", "Curated input/output examples."),
    ("f2", 1, 1, "Fine-tune\nmodel weights", "p", "Training changes parameters; cost, data and evaluation effort apply."),
    ("f3", 2, 1, "New model version,\nredeploy", "o", "Good for style, format and domain behaviour; poor for fast-changing facts and has no built-in citations."),
], [("r1", "r2"), ("r2", "r3"), ("f1", "f2"), ("f2", "f3")], groups=[("RAG: update the knowledge store", 0, 0, 2, 0), ("Fine-tuning: update the model", 0, 1, 2, 1)],
    legend=[("c", "Knowledge store"), ("p", "Model weights"), ("g", "Fast update"), ("o", "Slower cycle")], note="They solve different problems and can be combined: fine-tune for behaviour, retrieve for facts.", seq=["r1","r2","r3","f1","f2","f3"], gy=60)

D["d15"] = flow(15, "d15", "The AI agent loop", [
    ("o", 0, 0, "Observe\ngoal + state + inputs", "l", "Gather the goal, current state and any new information."),
    ("r", 1, 0, "Reason", "a", "The LLM interprets the situation and considers options."),
    ("a", 2, 0, "Plan", "a", "Choose the next step or a multi-step plan."),
    ("a", 3, 0, "Act\n(tool call)", "o", "The model requests an action; the runtime checks permissions and executes it."),
    ("or", 3, 1, "Observe result", "l", "Tool output becomes a new observation."),
    ("e", 2, 1, "Evaluate", "o", "Did the result move toward the goal? Any error?"),
    ("c", 1, 1, "Continue\n-> replan", "c", "If not done and within budget, loop again."),
    ("s", 0, 1, "Stop: goal met,\nbudget hit or escalate", "g", "Explicit stopping conditions prevent runaway loops."),
], [("o", "r"), ("r", "a"), ("a", "a"), ("a", "or"), ("or", "e"), ("e", "c"), ("e", "s", "done", "arcb"), ("c", "o", "loop", "arc")], legend=[("l", "Observation"), ("a", "Reasoning"), ("o", "Action / decision"), ("c", "Loop"), ("g", "Stop")],
    note="Without a loop and tools there is no agent; with no stopping condition there is a hazard.", seq=["o","r","a","a","or","e","c","s"])

def d16():
    info = {
     "goal": ("Goal", "Purpose: defines success. Input: user request. Output: objective and constraints. Depends on: user intent. Fails when: vague, conflicting or unverifiable goals."),
     "sys": ("System\ninstructions", "Purpose: role, rules, tone and boundaries. Input: developer policy. Output: constraints on behaviour. Depends on: prompt design. Fails when: overridden by injected text or contradictory rules."),
     "llm": ("LLM / reasoning\nmodel", "Purpose: interprets context, decides next step, emits tool calls or answers. Input: prompt with state, memory, tool schemas. Output: text or structured call. Depends on: model quality. Fails when: it hallucinates, mis-selects tools or loops."),
     "plan": ("Planning engine", "Purpose: decompose goal into steps and revise. Input: goal + state. Output: task list or next action. Depends on: LLM and state. Fails when: plans are unrealistic or never revised."),
     "mem": ("Memory", "Purpose: keep information beyond the context window. Input: events, summaries. Output: retrieved facts. Depends on: storage + retrieval. Fails when: poisoned, stale or leaks private data."),
     "state": ("State\nmanagement", "Purpose: track progress (step, results, flags). Input: tool results. Output: current state object. Depends on: runtime. Fails when: state is lost or inconsistent after errors."),
     "schema": ("Tool schemas", "Purpose: describe tools (name, parameters, types) so the model can request them. Input: developer definitions. Output: callable interface. Depends on: tool contracts. Fails when: ambiguous descriptions cause wrong tool choice."),
     "exec": ("Action execution\n(runtime)", "Purpose: validate and run the requested call. Input: tool-call JSON. Output: tool result or error. Depends on: permissions, network. Fails when: timeouts, side effects, missing validation."),
     "obs": ("Observation", "Purpose: feed results back to the model. Input: tool outputs. Output: formatted observation text. Depends on: executor. Fails when: results are too long, untrusted or carry injected instructions."),
     "fb": ("Feedback loop", "Purpose: evaluate results and decide whether to continue. Input: observations + goal. Output: continue/replan/stop. Depends on: evaluator. Fails when: no evaluation, so errors compound."),
     "err": ("Error handling", "Purpose: retries, fallbacks, escalation. Input: errors. Output: recovery action. Depends on: policies. Fails when: blind retries repeat non-idempotent actions."),
     "stop": ("Stopping\nconditions", "Purpose: end safely. Input: state, budget. Output: halt signal. Depends on: limits on steps, tokens, time, cost. Fails when: missing, producing runaway loops and bills."),
     "hum": ("Human approval", "Purpose: gate risky or irreversible actions. Input: proposed action + context. Output: approve/reject/edit. Depends on: risk policy. Fails when: rubber-stamping or poor context shown to reviewer."),
    }
    pos = {"goal": (0, 0), "sys": (1, 0), "plan": (0, 1), "llm": (1, 1), "mem": (2, 1), "schema": (0, 2), "exec": (1, 2), "state": (2, 2), "obs": (0, 3), "fb": (1, 3), "err": (2, 3), "stop": (0, 4), "hum": (1, 4)}
    cls = {"goal": "l", "sys": "l", "plan": "a", "llm": "a", "mem": "c", "schema": "o", "exec": "o", "state": "c", "obs": "l", "fb": "o", "err": "r", "stop": "g", "hum": "g"}
    ns = [(k, c, r, info[k][0], cls[k], info[k][1]) for k, (c, r) in pos.items()]
    ed = [("goal", "plan"), ("sys", "llm"), ("plan", "llm"), ("mem", "llm"), ("llm", "exec"), ("schema", "exec", "", "dash"), ("exec", "state"), ("exec", "obs", "", ""), ("obs", "fb"), ("fb", "err", "", "dash"), ("fb", "stop", "", ""), ("exec", "hum", "", "dash")]
    return flow(16, "d16", "Anatomy of an AI agent (select a component)", ns, ed, legend=[("l", "Input / context"), ("a", "Reasoning"), ("c", "Memory / state"), ("o", "Execution / decision"), ("r", "Failure handling"), ("g", "Control / stop")],
                note="Not every agent has every component. The LLM is one component; the agent is the whole system around it.", seq=["goal","sys","plan","mem","llm","schema","exec","state","obs","fb","err","stop","hum"], bw=170)
D["d16"] = d16()

D["d17"] = flow(17, "d17", "Tool-calling lifecycle", [
    ("u", 0, 0, "1. User asks\n'Umbrella in Chennai?'", "l", "The user's request."),
    ("rt", 1, 0, "2. Runtime sends\nmessage + tool schemas", "o", "The application sends the conversation and the list of tools the model may request."),
    ("m1", 2, 0, "3. LLM emits\ntool_call JSON", "a", "The model outputs a structured request, e.g. get_weather(city='Chennai'). It does not run anything itself."),
    ("v", 3, 0, "4. Runtime validates\n+ checks permissions", "o", "Arguments are validated against the schema and allowed by policy."),
    ("t", 3, 1, "5. Tool executes\n(weather API)", "c", "The application executes the function; this is where real side effects happen."),
    ("rs", 2, 1, "6. Result returned\nas observation", "o", "Structured output is added to the conversation."),
    ("m2", 1, 1, "7. LLM interprets\nresult, writes answer", "a", "The model reads the tool result and produces the final response."),
    ("a", 0, 1, "8. User receives\nanswer", "g", "'Yes, carry an umbrella: 80% chance of rain' (illustrative)."),
], [("u", "rt"), ("rt", "m1"), ("m1", "v"), ("v", "t"), ("t", "rs"), ("rs", "m2"), ("m2", "a")], legend=[("l", "User"), ("o", "Runtime / application"), ("a", "LLM"), ("c", "External tool"), ("g", "Result")],
    note="The model requests; the runtime executes. Permissions and validation live in the runtime, not in the prompt.", seq=["u","rt","m1","v","t","rs","m2","a"])

D["d18"] = flow(18, "d18", "Agent memory architecture and how it differs from RAG", [
    ("cw", 1, 0, "Context window\n(working memory)", "a", "Everything the model can see right now. Limited and erased between calls unless re-sent."),
    ("ch", 0, 1, "Conversation history\n(recent turns)", "l", "Recent messages; trimmed or summarised when the window fills."),
    ("lt", 1, 1, "Long-term memory\n(vector + structured)", "c", "User preferences, past episodes, learned facts, written by the agent and retrieved when relevant."),
    ("kb", 2, 1, "RAG knowledge base\n(organisation corpus)", "c", "Curated reference documents, usually read-only for the agent."),
    ("sm", 0, 2, "Summariser", "o", "Compresses old turns before they are dropped."),
    ("wr", 1, 2, "Memory writer\n+ expiry rules", "o", "Decides what to store, when it expires and what is private."),
    ("po", 2, 2, "Risk: poisoning,\nstale or leaked data", "r", "Untrusted content stored as memory can influence later runs."),
], [("ch", "cw"), ("lt", "cw", "retrieve"), ("kb", "cw", "retrieve"), ("ch", "sm", "", "dash"), ("sm", "lt", "", "dash"), ("wr", "lt"), ("po", "wr", "", "dash")], legend=[("a", "Model input"), ("l", "Recent"), ("c", "Persistent stores"), ("o", "Management"), ("r", "Risk")],
    note="Context window, conversation history, persistent memory and RAG knowledge are four different things that are often confused.", seq=["ch","cw","lt","kb","sm","wr","po"])

D["d19"] = flow(19, "d19", "Planning: goal decomposition into a task graph", [
    ("g", 0, 1, "Goal:\nPlan a 3-day trip", "l", "High-level user goal."),
    ("t1", 1, 1, "T1 Find\nflights (2h)", "a", "No dependencies; can start immediately."),
    ("t2", 2, 0, "T2 Check\nweather (3h)", "a", "Depends on T1 dates."),
    ("t3", 2, 2, "T3 Search\nhotels (2h)", "a", "Depends on T1 dates; independent of T2, so T2 and T3 can run in parallel."),
    ("t4", 3, 1, "T4 Build\nitinerary (4h)", "o", "Needs T2 and T3 results."),
    ("t5", 4, 1, "T5 Human\napproval (1h)", "g", "User approves before any booking."),
], [("g", "t1"), ("t1", "t2"), ("t1", "t3"), ("t2", "t4"), ("t3", "t4"), ("t4", "t5"), ("t5", "t1", "replan if rejected", "arcb")], legend=[("l", "Goal"), ("a", "Subtasks"), ("o", "Join step"), ("g", "Approval")],
    note="Durations are illustrative. Critical path T1 -> T2 -> T4 -> T5 = 2 + 3 + 4 + 1 = 10 hours; serial total = 12 hours.", seq=["g","t1","t2","t3","t4","t5"], bw=130, gx=36)

D["d20"] = flow(20, "d20", "AI agent vs Agentic AI (as defined in this handbook)", [
    ("a1", 0, 0, "Goal + inputs", "l", "A single agent receives a goal."),
    ("a2", 0, 1, "LLM + tools\n+ loop", "a", "One reasoning loop that calls tools."),
    ("a3", 0, 2, "Result", "g", "Final outcome."),
    ("g1", 2, 0, "Orchestrator /\nplanner", "o", "Decomposes the goal and routes work, tracks state."),
    ("g2", 3, 0, "Agent A\nResearch", "a", "Specialist agent."),
    ("g3", 3, 1, "Agent B\nAnalysis", "a", "Specialist agent."),
    ("g4", 3, 2, "Agent C\nReview", "a", "Reviewer or critic."),
    ("g5", 2, 1, "Shared state +\nmemory", "c", "Common store of tasks, results and context."),
    ("g6", 2, 2, "Governance:\npermissions, HITL, audit", "r", "Policy checks, human approval, logging, budgets."),
], [("a1", "a2"), ("a2", "a3"), ("g1", "g2"), ("g1", "g3"), ("g1", "g4"), ("g2", "g5", "", "dash"), ("g3", "g5", "", "dash"), ("g4", "g5", "", "dash"), ("g6", "g1", "", "dash")],
    groups=[("AI agent (component)", 0, 0, 0, 2), ("Agentic system (architecture)", 2, 0, 3, 2)], legend=[("l", "Input"), ("a", "Agent"), ("o", "Orchestration"), ("c", "State"), ("r", "Governance"), ("g", "Result")],
    note="An agentic system may use one agent or many; the defining features are goal-directed planning, action, feedback and adaptation under governance.", seq=["a1","a2","a3","g1","g2","g3","g4","g5","g6"])

D["d21"] = flow(21, "d21", "Agentic workflow", [
    ("tr", 0, 1, "Trigger\n(request / event)", "l", "Starts the workflow."),
    ("pl", 1, 1, "Plan /\nclassify", "a", "LLM decomposes or classifies the task."),
    ("ro", 2, 1, "Router", "o", "Chooses a branch: tool, RAG, agent or fixed step."),
    ("ta", 3, 0, "Tool / API step", "c", "Deterministic action with validation."),
    ("tb", 3, 1, "RAG step", "c", "Retrieval and grounded answer."),
    ("tc", 3, 2, "Specialist agent", "a", "Handles open-ended sub-tasks."),
    ("ev", 4, 1, "Evaluate +\ncheckpoint", "o", "Check quality, save state so a failure can resume."),
    ("ha", 5, 1, "Human approval\n(if risky)", "g", "Gate before irreversible actions."),
    ("fi", 5, 0, "Done +\naudit trail", "g", "Final result and logged decisions."),
], [("tr", "pl"), ("pl", "ro"), ("ro", "ta"), ("ro", "tb"), ("ro", "tc"), ("ta", "ev"), ("tb", "ev"), ("tc", "ev"), ("ev", "ha"), ("ha", "fi"), ("ev", "pl", "replan / retry", "arcb")], legend=[("l", "Trigger"), ("a", "LLM reasoning"), ("o", "Control"), ("c", "Deterministic step"), ("g", "Gate / result")],
    note="Mixing fixed steps with LLM-decided branches keeps flexibility where needed and predictability elsewhere.", seq=["tr","pl","ro","ta","tb","tc","ev","ha","fi"], bw=135, gx=30)

D["d22"] = flow(22, "d22", "Supervisor-worker architecture", [
    ("u", 1, 0, "User goal", "l", "Entry point."),
    ("s", 1, 1, "Supervisor agent", "o", "Plans, delegates sub-tasks, monitors, merges results and decides when done."),
    ("w1", 0, 2, "Worker:\nResearch", "a", "Gathers information with search/RAG tools."),
    ("w2", 1, 2, "Worker:\nCoder / analyst", "a", "Produces calculations or code."),
    ("w3", 2, 2, "Worker:\nReviewer", "a", "Checks outputs against requirements."),
    ("st", 2, 1, "Shared state", "c", "Task list, partial results and decisions visible to the supervisor."),
    ("o", 1, 3, "Aggregated result", "g", "Merged final output, reviewed before returning."),
], [("u", "s"), ("s", "w1", "task"), ("s", "w2", "task"), ("s", "w3", "task"), ("w1", "st", "", "dash"), ("w2", "st", "", "dash"), ("w3", "st", "", "dash"), ("w2", "o"), ("w1", "o", "", "dash"), ("w3", "o", "", "dash")],
    legend=[("l", "User"), ("o", "Supervisor"), ("a", "Workers"), ("c", "State"), ("g", "Result")], note="The supervisor is a coordination point: it is also a bottleneck and a single point of failure.", seq=["u","s","w1","w2","w3","st","o"], gy=50)

D["d23"] = flow(23, "d23", "Multi-agent architecture: agents communicating through shared state", [
    ("a", 0, 0, "Planner agent", "a", "Posts tasks to the shared state."),
    ("b", 2, 0, "Research agent", "a", "Reads tasks, posts findings."),
    ("c", 0, 2, "Writer agent", "a", "Reads findings, posts a draft."),
    ("d", 2, 2, "Critic agent", "a", "Reads the draft, posts critique."),
    ("s", 1, 1, "Shared state /\nmessage bus", "c", "A blackboard or message queue where tasks, results and critiques are exchanged with IDs and timestamps."),
], [("a", "s", "task"), ("s", "b", "task"), ("b", "s", "findings", "dash"), ("s", "c", "findings"), ("c", "s", "draft", "dash"), ("s", "d", "draft"), ("d", "s", "critique", "dash")],
    legend=[("a", "Agents"), ("c", "Shared state")], note="Messages are structured and logged; free-form chat between agents is harder to audit and can amplify errors.", seq=["a","s","b","c","d"], bw=160, gx=60)

D["d24"] = flow(24, "d24", "Human-in-the-loop workflow", [
    ("a", 0, 0, "Agent proposes\naction", "a", "E.g. 'refund $450 to customer'."),
    ("r", 1, 0, "Risk classifier\n+ policy checks", "o", "Rules and thresholds classify risk by impact, reversibility and confidence."),
    ("lo", 2, 0, "Low risk:\nauto-execute", "c", "Safe, reversible, within limits."),
    ("hi", 2, 1, "High risk:\nsend to human", "r", "Shows the reviewer the proposal, evidence and consequences."),
    ("h", 1, 1, "Human decision:\napprove / edit / reject", "g", "Human can approve, edit or reject; the decision is recorded."),
    ("ex", 3, 0, "Execute action", "c", "Executed with the approving identity recorded."),
    ("au", 3, 1, "Audit log", "l", "Immutable record of proposal, decision, who and when."),
], [("a", "r"), ("r", "lo", "low"), ("r", "hi", "high"), ("hi", "h"), ("h", "ex", "approved", "arc"), ("lo", "ex"), ("ex", "au"), ("h", "a", "rejected: retry", "arcb")], legend=[("a", "Agent"), ("o", "Policy"), ("c", "Automatic path"), ("r", "Escalation"), ("g", "Human"), ("l", "Audit")],
    note="Approval must be enforced by the runtime; an agent must not be able to skip the gate.", seq=["a","r","lo","hi","h","ex","au"])

D["d25"] = flow(25, "d25", "Combined LLM + RAG + agents + agentic orchestration", [
    ("u", 0, 0, "User + interface", "l", "Requests and approvals come through the application."),
    ("or", 1, 0, "Agent orchestrator", "y", "Plans, routes, tracks state and enforces limits (agentic layer)."),
    ("rg", 2, 0, "RAG retrieval", "c", "Permission-aware retrieval over indexed knowledge."),
    ("db", 2, 1, "Database / API\ntools", "c", "Structured data and actions through typed tool interfaces."),
    ("sa", 2, 2, "Specialist agent", "a", "Delegated sub-task agent."),
    ("ll", 1, 1, "LLM(s)", "p", "Language reasoning and generation used by every layer."),
    ("va", 1, 2, "Validation +\npermission checks", "r", "Schema checks, policy checks, injection filters."),
    ("ha", 0, 2, "Human approval", "g", "Gate for high-impact actions."),
    ("ex", 0, 1, "Action execution\n+ audit", "g", "Executes approved actions; every step logged."),
], [("u", "or"), ("or", "rg"), ("or", "db"), ("or", "sa"), ("or", "ll", "", "dash"), ("rg", "ll", "", "dash"), ("db", "va", "", "dash"), ("ll", "va"), ("va", "ha"), ("ha", "ex"), ("ex", "u", "result", "dash")],
    legend=[("l", "User"), ("y", "Agentic orchestration"), ("c", "RAG / tools"), ("p", "LLM"), ("a", "AI agent"), ("r", "Safety checks"), ("g", "Approval / action")],
    note="Each layer is optional: use only what the problem needs. LLM = capability, RAG = knowledge, agent = actor, agentic orchestration = coordination.", seq=["u","or","rg","db","sa","ll","va","ha","ex"], bw=165)

D["d26"] = flow(26, "d26", "Enterprise production architecture", [
    ("us", 0, 0, "Users / clients", "l", "Web, mobile, internal tools, APIs."),
    ("gw", 1, 0, "API gateway +\nauthN/authZ", "r", "Authentication, authorisation, rate limits, tenant resolution."),
    ("or", 2, 0, "Orchestrator /\nagent runtime", "y", "Runs workflows, tracks state, enforces budgets, retries and circuit breakers."),
    ("lg", 3, 0, "LLM gateway", "p", "Routes to model providers, applies prompt versions, logs tokens and cost, fallbacks."),
    ("rs", 2, 1, "RAG service", "c", "Retrieval with tenant and ACL filtering over versioned indexes."),
    ("tg", 3, 1, "Tool gateway", "c", "Typed, least-privilege access to APIs and databases; secrets stay here."),
    ("ds", 2, 2, "Data stores:\nvector, SQL, object", "c", "Indexes and business data with encryption and retention."),
    ("hu", 1, 1, "Human review\nqueue", "g", "Approvals and escalations."),
    ("ob", 0, 2, "Observability:\ntraces, metrics, audit", "g", "Traces every step; audit log immutable."),
    ("ev", 1, 2, "Evaluation +\nregression tests", "g", "Offline and online evals gate model, prompt and index changes."),
], [("us", "gw"), ("gw", "or"), ("or", "lg"), ("or", "rs"), ("or", "tg", "", ""), ("rs", "ds"), ("tg", "ds", "", "dash"), ("or", "hu", "", "dash"), ("or", "ob", "", "dash"), ("ev", "or", "", "dash")],
    legend=[("l", "Clients"), ("r", "Security"), ("o", "Runtime"), ("p", "Model access"), ("c", "Knowledge / tools"), ("g", "Oversight / quality")],
    note="Cross-cutting concerns (security, observability, evaluation, versioning) are first-class components, not afterthoughts.", seq=["us","gw","or","lg","rs","tg","ds","hu","ob","ev"], bw=160, gx=30)


# ---------- compact chain diagrams for RAG variants (extra diagrams) ----------
def chain(num, did, title, steps, back=None, note="", per_row=4):
    ns, es = [], []
    for k, s in enumerate(steps):
        label, cls, info = s
        ns.append((f"s{k}", k % per_row, k // per_row, label, cls, info))
        if k: es.append((f"s{k-1}", f"s{k}"))
    if back: es.append((f"s{back[1]}", f"s{back[0]}", back[2], "arc" if (back[1]//per_row)==(back[0]//per_row) else "dash"))
    return flow(num, did, title, ns, es, bw=150, bh=50, gy=40, legend=[("l","Input / output"),("c","Retrieval / knowledge"),("p","Model step"),("o","Control / decision"),("g","Result")], note=note, seq=[f"s{k}" for k in range(len(steps))])

V = {}
def addv(key, title, steps, back=None, note=""):
    V[key] = chain(27+len(V), key, title, steps, back, note)
addv("v01","Naive RAG",[("User query","l","The question."),("Embed query","c","Embedding model turns it into a vector."),("Top-K vector search","c","Nearest chunks by similarity."),("Stuff chunks\ninto prompt","o","Chunks pasted into the prompt."),("LLM answer","p","Generates from the context."),("Answer","g","Output, usually without verification.")],note="Fast to build; quality limited by chunking and a single retrieval pass.")
addv("v02","Advanced RAG",[("User query","l","Question."),("Rewrite /\nexpand query","o","Improves recall."),("Hybrid search\n(dense + BM25)","c","Candidates from two retrievers."),("Rerank","o","Cross-encoder reorders."),("Compress +\nassemble context","o","Trim and order."),("LLM answer","p","Grounded generation."),("Verify citations","o","Check claims against sources."),("Answer + sources","g","Output.")],note="Adds pre-retrieval, post-retrieval and verification steps around naive RAG.")
addv("v03","Modular RAG",[("User query","l","Question."),("Router","o","Chooses which modules to run."),("Retriever module","c","Vector, keyword or SQL retriever."),("Reranker /\nfilter module","c","Optional quality module."),("Memory / tool\nmodules","c","Optional modules."),("Generator","p","LLM."),("Post-check","o","Guardrails and validation."),("Answer","g","Output.")],note="Components are swappable modules composed per request or per use case.")
addv("v04","Hybrid RAG",[("User query","l","Question."),("Dense search","c","Semantic candidates."),("BM25 search","c","Lexical candidates."),("Fusion (RRF)","o","Combine ranks."),("Rerank","o","Reorder."),("LLM answer","p","Generate."),("Answer","g","Output.")],note="Hybrid = combining retrieval methods (dense + sparse). It says nothing about graphs or agents.")
addv("v05","Multimodal RAG",[("Text / image /\ntable sources","l","Mixed content."),("Modality encoders\nor captioners","c","Embed or describe each modality."),("Index (shared or\nper-modality)","c","Stores vectors and links to originals."),("User query\n(text or image)","l","Query can be either."),("Cross-modal\nretrieval","c","Finds matching items."),("Multimodal LLM","p","Reads text and images."),("Answer","g","Output.")],note="Needs encoders and storage for each modality, so cost and complexity rise.")
addv("v06","GraphRAG",[("Documents","l","Source text."),("Extract entities +\nrelations","p","LLM or NLP builds triples."),("Knowledge graph\n+ communities","c","Nodes, edges, community summaries."),("User query","l","Question."),("Graph traversal /\ncommunity summaries","c","Follow relationships or summarise clusters."),("LLM answer","p","Synthesises from graph context."),("Answer","g","Output.")],note="Strong for relationship and whole-corpus questions; costly to build and update.")
addv("v07","Agentic RAG",[("User query","l","Question."),("Agent plans","p","Decides what to look up."),("Choose tool\n(vector/SQL/web)","o","Dynamic retrieval strategy."),("Retrieve","c","Run the tool."),("Evaluate:\nenough evidence?","o","Judge sufficiency."),("Answer","g","Output when sufficient.")],back=(1,4,"loop until sufficient"),note="Retrieval becomes a decision made at query time by an agent loop.")
addv("v08","Corrective RAG",[("User query","l","Question."),("Retrieve","c","First-pass retrieval."),("Grade relevance","o","Evaluator scores each chunk."),("Relevant?","o","Decision."),("Rewrite / web\nsearch fallback","c","If poor, retrieve elsewhere."),("Generate","p","Answer from filtered evidence."),("Answer","g","Output.")],note="Adds a retrieval evaluator that can trigger correction before generation.")
addv("v09","Self-RAG",[("User query","l","Question."),("Retrieve\nneeded?","o","Model decides whether to retrieve."),("Retrieve","c","If needed."),("Generate","p","Draft."),("Self-critique:\nsupported? useful?","o","Model scores its own output using reflection signals."),("Revise or accept","o","Regenerate or finish."),("Answer","g","Output.")],note="Self-RAG trains/prompts a model to decide when to retrieve and to critique its output.")
addv("v10","Hierarchical RAG",[("User query","l","Question."),("Search document /\nsection summaries","c","Coarse level first."),("Select top\nsections","o","Narrow the scope."),("Search chunks\nwithin sections","c","Fine level."),("LLM answer","p","Generate."),("Answer","g","Output.")],note="Two-level search reduces noise in very large corpora.")
addv("v11","Multi-hop retrieval",[("Question","l","E.g. 'Who leads the team that built X?'"),("Retrieve hop 1","c","Find the team."),("Extract bridge\nentity","p","Team name."),("Retrieve hop 2","c","Find the lead."),("Answer","g","Combined answer.")],back=(1,3,"next hop"),note="Each retrieval depends on what the previous one found.")
addv("v12","Query rewriting",[("User query","l","Often ambiguous."),("LLM rewrite /\nexpand / HyDE","p","Rewrites, adds terms or writes a hypothetical answer to embed."),("Retrieve","c","Search with improved query."),("Context to LLM","o","Continue as normal.")],note="Improves recall for vague, conversational queries.")
addv("v13","Query decomposition",[("Complex question","l","Several parts."),("Split into\nsub-questions","p","LLM planner."),("Retrieve each\n(parallel)","c","One search per part."),("Merge evidence","o","Combine and de-duplicate."),("LLM answer","p","Final synthesis."),("Answer","g","Output.")],note="Handles questions needing several documents.")
addv("v14","Parent-child retrieval",[("Index small\nchild chunks","c","Precise matching."),("Query matches\na child","c","High precision."),("Fetch parent\npassage","c","Surrounding larger context."),("LLM answer","p","Generate."),("Answer","g","Output.")],note="Match small, read large: precision of small chunks, context of large ones.")
addv("v15","Context compression",[("Retrieve top-N","c","Many chunks."),("Compress:\nextract relevant\nsentences","p","Extractive or LLM-based."),("Reduced context","o","Fewer tokens."),("LLM answer","p","Generate."),("Answer","g","Output.")],note="Lowers cost and noise; risks dropping a needed detail.")
D.update(V)


# ---------- Four Pillars additions ----------
PL=[("p","Pillar 1: LLM"),("c","Pillar 2: RAG"),("a","Pillar 3: AI agent"),("y","Pillar 4: Agentic AI")]
D["dp1"] = flow(1, "dp1", "The four pillars: what each one adds", [
    ("q", 0, 0, "Question\nor task", "l", "Every application starts with a question or a goal."),
    ("llm", 0, 1, "1  LLM\nmodel capability", "p", "Generates language from learned parameters plus the prompt. Knowledge is frozen at training time."),
    ("rag", 1, 1, "2  RAG\nexternal knowledge", "c", "Retrieves relevant passages from external data and places them in the prompt so the LLM can ground its answer. RAG is an architecture, not a model."),
    ("ag", 2, 1, "3  AI agent\ntools + loop", "a", "A system that observes, decides, calls tools through a runtime and repeats until a goal or stop condition is reached."),
    ("agc", 3, 1, "4  Agentic AI\nplanning + orchestration", "y", "A design approach: goal-directed planning, execution, feedback and coordination, with governed autonomy. May use one agent or many."),
    ("out", 3, 0, "Result,\naction or report", "g", "A grounded answer or a completed task."),
], [("q", "llm"), ("llm", "rag", "+ ext. data"), ("rag", "ag", "+ tools, loop"), ("ag", "agc", "+ orchestration"), ("agc", "out")],
    legend=PL+[("l","Input"),("g","Output")], note="Read left to right as 'builds on', not 'replaces'. The pillars are layers that combine: an agentic system typically uses an agent, which uses an LLM, which may be grounded by RAG.", seq=["q","llm","rag","ag","agc","out"], bw=150, gx=100)

D["dp3"] = chain(3, "dp3", "Evolution of AI applications (illustrative)", [
    ("Traditional\nsoftware","l","Fixed code written by programmers."),
    ("Rule-based\nautomation","l","If-then rules and scripted workflows."),
    ("Machine\nlearning","p","Models learn patterns from labelled data."),
    ("Deep\nlearning","p","Neural networks learn their own features."),
    ("Generative AI","p","Models generate text, images, audio, code."),
    ("LLM-powered\napps","p","Prompted language models inside an application."),
    ("Retrieval-augmented\napps","c","LLM + external knowledge (RAG)."),
    ("Tool-using\nagents","a","LLM that calls tools in a loop."),
    ("Agentic\nworkflows","y","Planned, stateful, governed multi-step execution."),
    ("Multi-agent\nsystems","y","Specialised agents coordinated by an orchestrator.")],
    note="Each step adds capability and also cost, risk and complexity. Older approaches remain the right answer for many problems.", per_row=5)

D["dp4"] = chain(4, "dp4", "LLM architecture: from prompt to generated token", [
    ("Prompt text","l","The input text, including system instructions."),
    ("Tokeniser","p","Splits text into tokens and maps them to integer IDs."),
    ("Embedding +\nposition","p","Each token ID becomes a vector; position information is added."),
    ("N x Transformer\nblocks","p","Attention and feed-forward layers repeated N times."),
    ("Output layer\n(logits)","p","One score per vocabulary token."),
    ("Softmax +\nsampling","o","Scores become probabilities; one token is selected."),
    ("Next token","g","Appended to the sequence; the loop repeats until a stop token.")],
    back=(1,6,"append and repeat"), note="Generation is autoregressive: each new token is produced by running the sequence so far through the model again (with a KV cache to avoid recomputation).", per_row=4)

D["dp11"] = chain(11, "dp11", "Chunking architecture", [
    ("Source\ndocument","l","PDF, wiki page, ticket, contract."),
    ("Parse + clean","c","Extract text, tables and headings; remove boilerplate."),
    ("Split by structure\n(sections, size)","c","Prefer natural boundaries; enforce a maximum token size."),
    ("Add overlap","o","Repeat a small tail of the previous chunk so facts at boundaries are not cut."),
    ("Attach metadata","c","Source, section, date, owner, access-control labels."),
    ("Chunk store","g","Chunks ready for embedding and indexing.")],
    note="Example: 200-word chunks with 40-word overlap start every 160 words. Smaller chunks are more precise; larger chunks carry more context.", per_row=3)

D["dp12"] = chain(12, "dp12", "Embedding generation", [
    ("Chunk text","l","The passage to represent."),
    ("Tokenise","p","Same idea as for an LLM, using the embedding model's own tokeniser."),
    ("Encoder model","p","A neural network that reads the whole passage."),
    ("Pool tokens\ninto one vector","p","Average or special-token pooling gives one vector per chunk."),
    ("Normalise","o","Scale to unit length so dot product equals cosine similarity."),
    ("Vector (e.g. 768\nnumbers) -> index","c","Stored with the chunk ID and metadata in a vector index.")],
    note="Query and chunks must be embedded with the same model. Dimensionality (such as 768 or 1536) depends on the model chosen.", per_row=3)

D["dp13"] = chain(13, "dp13", "Dense retrieval", [
    ("User query","l","Natural-language question."),
    ("Embed query","c","Same embedding model used at indexing time."),
    ("ANN search in\nvector index","c","Approximate nearest-neighbour search (for example HNSW)."),
    ("Rank by cosine\nsimilarity","o","Closer vectors mean closer meaning."),
    ("Top-K chunks","g","Candidates passed to the next stage.")],
    note="Dense retrieval matches meaning, so it finds paraphrases, but can miss exact identifiers such as part numbers.", per_row=5)

D["dp14"] = chain(14, "dp14", "Sparse (keyword) retrieval", [
    ("User query","l","Natural-language question."),
    ("Analyse terms","c","Lowercase, tokenise, optionally stem; remove stop-words."),
    ("Inverted-index\nlookup","c","Term -> list of documents containing it."),
    ("BM25 scoring","o","Scores by term frequency, rarity (IDF) and length."),
    ("Top-K chunks","g","Candidates passed to the next stage.")],
    note="Sparse retrieval matches exact words, so it is strong for names and codes, but misses synonyms.", per_row=5)

D["dp16"] = chain(16, "dp16", "RAG generation flow", [
    ("Question","l","User input."),
    ("Retrieved\nchunks","c","Top-K passages after reranking."),
    ("Assemble prompt:\ninstructions +\ncontext + question","o","Order, deduplicate, label sources and trim to the token budget."),
    ("LLM generates","p","Instructed to answer only from the context and to cite."),
    ("Check citations /\nabstain if weak","o","Optional verification step."),
    ("Answer + sources","g","Grounded output with references.")],
    note="Retrieval does not guarantee a correct answer: the LLM can still ignore, misread or over-trust the context.", per_row=3)

D["dp23"] = flow(23, "dp23", "Single-agent architecture", [
    ("u", 0, 1, "User goal", "l", "The task the agent should accomplish."),
    ("ag", 1, 1, "Agent runtime\n(loop + state)", "a", "Runs the loop: build prompt, call model, execute requested tool, record the observation, decide whether to stop."),
    ("llm", 2, 0, "LLM\n(reasoning)", "p", "Chooses the next action or the final answer. It requests tools; it does not run them."),
    ("tr", 2, 2, "Tool registry\n+ schemas", "c", "Describes the available tools and their argument schemas."),
    ("tl", 3, 2, "Tools\n(search, code, API, DB)", "c", "Executed by the runtime; results return as observations."),
    ("mem", 1, 0, "Memory / state", "c", "Conversation, scratchpad and long-term memory."),
    ("gr", 1, 2, "Guardrails +\napproval", "r", "Permission checks and human approval for risky actions."),
    ("out", 3, 1, "Final result", "g", "Returned when the goal is met or a stop condition is hit."),
], [("u", "ag"), ("ag", "llm", "prompt"), ("llm", "ag", "action", "dash"), ("ag", "tr"), ("tr", "tl"), ("ag", "mem", "", "dash"), ("ag", "gr", "", "dash"), ("ag", "out")],
    legend=[("l","Input"),("a","Agent runtime"),("p","LLM"),("c","Tools / memory"),("r","Safety"),("g","Output")],
    note="One reasoning loop, one set of tools, one memory. This is an agent; adding planning across several agents, handoffs and governance moves toward agentic systems.", seq=["u","ag","llm","tr","tl","gr","mem","out"], bw=160)

# numbering: the 28 mandatory diagrams first (in the order of the master prompt), then supporting diagrams
REQ=["dp1","d01","dp3","dp4","d05","d06","d07","d08","d09","d10","dp11","dp12","dp13","dp14","d13","dp16","d15","d16","d17","d18","d19","d21","dp23","d23","d22","d24","d25","d26"]
import re as _re
def _renum():
    n=0; order=list(REQ)+[k for k in sorted(D) if k not in REQ]
    for k in order:
        n+=1
        D[k]=_re.sub(r"<b>Diagram \d+</b>", f"<b>Diagram {n}</b>", D[k], count=1)
    return n
TOTAL=_renum()

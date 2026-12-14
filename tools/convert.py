#!/usr/bin/env python3
"""Convert the Sycophancy Part 1 script (markdown exported from the Docs script)
into Ren'Py .rpy files.

Usage: python3 tools/convert.py <src_dir> <game_dir>

Script conventions understood (see the Overview tab of the script doc):
  ### N.M · Place · Time          scene heading  -> label sN_M + location card
  [BG: x] [CG: x] [SFX: x] ...   staging tags
  plain paragraph                narration
  *italic paragraph*             Tristan's thought
  **Name:** (direction) line     dialogue
  **CHOICE** / **DEDUCTION**     menu; numbered options with "→ var +N, flag = v"
  **INVESTIGATE** / **FREE-TIME CHOICE**   pick-several loop
  If N: / If cond: / Otherwise: / All paths continue:   branching
"""
from split_lines import split_rpy, place_clues, count_clues
import re, sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from patches import PATCHES

CHAPTERS = [("pro", "prologue", "Prologue"), ("ch1", "chapter1", "Chapter 1"),
            ("ch2", "chapter2", "Chapter 2"), ("ch3", "chapter3", "Chapter 3"),
            ("ch4", "chapter4", "Chapter 4"), ("ch5", "chapter5", "Chapter 5")]

CHARS = {
    "Tristan": "tr", "Helios": "he", "Safrene": "sf", "Rudiger": "ru", "Librarian": "li",
    "Laviene": "lv", "Nozel": "nz", "Meriel": "me", "Headmaster": "hm", "Fredrich": "fr",
    "Professor of Diplomacy": "pd", "Felix": "fx", "Penelope": "pe", "Mother": "mo",
    "Ester": "es", "Professor of History and Geography": "pg", "Guard": "gu",
    "Father": "fa", "Chimera": "chm", "Cleaner": "cl",
}

NUMERIC = set()      # variables changed with +N / -N
FLAGS = {}           # variable -> example value
BGS, CGS = set(), set()
ENDINGS = {"framed": "ending_framed", "silenced": "ending_silenced", "brother": "ending_brother",
           "dread": "ending_brother"}

def esc(s):
    s = s.replace("\\", "").replace('"', '\\"')
    s = s.replace("[", "[[").replace("{", "{{")
    s = re.sub(r"\*\*(.+?)\*\*", r"{b}\1{/b}", s)
    s = re.sub(r"\*(.+?)\*", r"{i}\1{/i}", s)
    s = s.replace("*", "")
    return s.strip()

def label_for(num):
    num = num.strip()
    if num.startswith("P."):
        return "pro_" + num[2:]
    return "s" + num.replace(".", "_")

# ---------------------------------------------------------------- conditions
COND_MAP = {
    "Meriel route": "west_route == 1",
    "Rudiger route": "west_route == 2",
}

def py_cond(raw):
    raw = raw.strip()
    if raw in COND_MAP:
        return COND_MAP[raw]
    def atom(a):
        a = a.strip()
        neg = False
        if a.startswith("not "):
            neg, a = True, a[4:].strip()
        if a == "not":
            return None
        m = re.fullmatch(r"(\w+) (\-?\d+) or more", a)
        if m:
            NUMERIC.add(m[1]); e = f"{m[1]} >= {m[2]}"
        elif re.fullmatch(r"(\w+) (\-?\d+) or less", a):
            m = re.fullmatch(r"(\w+) (\-?\d+) or less", a); NUMERIC.add(m[1]); e = f"{m[1]} <= {m[2]}"
        elif re.fullmatch(r"(\w+) less than (\-?\d+)", a):
            m = re.fullmatch(r"(\w+) less than (\-?\d+)", a); NUMERIC.add(m[1]); e = f"{m[1]} < {m[2]}"
        elif re.fullmatch(r"(\w+) = (\w+)", a):
            m = re.fullmatch(r"(\w+) = (\w+)", a)
            v = m[2]
            if v in ("true", "false"):
                FLAGS.setdefault(m[1], False); e = m[1] if v == "true" else f"not {m[1]}"
            elif v.isdigit():
                FLAGS.setdefault(m[1], 0); e = f"{m[1]} == {v}"
            else:
                FLAGS.setdefault(m[1], None); e = f'{m[1]} == "{v}"'
        elif re.fullmatch(r"\w+", a):
            FLAGS.setdefault(a, False); e = a
        else:
            return None
        return f"not ({e})" if neg else e
    parts = re.split(r"\s+(and|or)\s+(?!more\b|less\b)", raw)
    out = []
    for p in parts:
        if p in ("and", "or"):
            out.append(p); continue
        e = atom(p)
        if e is None:
            return None
        out.append(e)
    return " ".join(out)

# ---------------------------------------------------------------- effects
def parse_effects(txt):
    """'courage +1, ester = framed (note)' -> list of python statements"""
    txt = re.sub(r"\([^)]*\)", "", txt)
    stmts = []
    for tok in re.split(r"[,;]|\.\s", txt):
        tok = tok.strip().rstrip(".")
        if not tok or "already counted" in tok:
            continue
        m = re.fullmatch(r"(\w+) ([+-]\d+)", tok)
        if m:
            NUMERIC.add(m[1]); stmts.append(f"{m[1]} += {int(m[2])}" if int(m[2]) >= 0 else f"{m[1]} -= {-int(m[2])}")
            continue
        m = re.fullmatch(r"(\w+) = (\w+)", tok)
        if m:
            v = m[2]
            if v in ("true", "false"):
                FLAGS.setdefault(m[1], False); stmts.append(f"{m[1]} = {v == 'true'}")
            elif re.fullmatch(r"-?\d+", v):
                FLAGS.setdefault(m[1], 0); stmts.append(f"{m[1]} = {v}")
            else:
                FLAGS.setdefault(m[1], None); stmts.append(f'{m[1]} = "{v}"')
    return stmts

def jump_in(text):
    m = re.search(r"\b(?:[Ss]kip|[Gg]o) to (\d+\.\d+)", text)
    if m:
        return label_for(m[1])
    m = re.search(r"\b[Gg]o to the (\w+) ending", text)
    if m:
        return ENDINGS[m[1].lower()]
    return None

# ---------------------------------------------------------------- emitter
class Emitter:
    def __init__(self, chap_label):
        self.lines = []
        self.chap = chap_label
        self.menu_id = 0
        # stack frames: dict(kind, depth, menu)
        self.stack = []
        self.menus = []   # dict(var, n, depth)
        self.pending_else_depth = None
        self.inv = None   # investigation state

    @property
    def depth(self):
        return len(self.stack)

    def ind(self, extra=0):
        base = 1 + (3 if self.inv and self.inv.get("in_opt") else 0)
        return "    " * (base + self.depth + extra)

    just_inline = False
    def emit(self, s, extra=0):
        self.just_inline = False
        self.lines.append(self.ind(extra) + s)

    def close_to(self, d):
        while self.depth > d:
            fr = self.stack.pop()
            if fr.get("empty_check") is not None and fr["empty_check"] == len(self.lines):
                self.lines.append(self.ind(1) + "pass")
        self.menus = [m for m in self.menus if m["depth"] <= self.depth]

    def open(self, head, kind, menu=None):
        self.emit(head)
        self.stack.append({"kind": kind, "menu": menu, "empty_check": len(self.lines)})

    def close_all(self):
        self.close_to(0)

def para_split(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text)]
    out = []
    for p in paras:
        if not p:
            continue
        # numbered lists stay together; other paragraphs split on single newlines
        if re.match(r"^\d+\. ", p):
            out.append(p)
        else:
            out.extend([x.strip() for x in p.split("\n") if x.strip()])
    return out

TAG_RE = re.compile(r"\[([A-Za-z ]+?):\s*([^\]]*)\]|\[(Day [^\]]*|End of Chapter \d+)\]")

def emit_tags(E, p):
    for m in TAG_RE.finditer(p):
        if m[3]:
            t = m[3]
            if t.startswith("End of Chapter"):
                E.emit(f'call chapter_end("{t}")')
            else:
                E.emit(f'$ show_day("{esc(t)}")')
            continue
        kind, val = m[1].strip(), m[2].strip()
        if kind == "BG":
            name, _, mod = val.partition(",")
            name = name.strip(); BGS.add(name)
            if "desaturated" in mod:
                E.emit(f"scene bg {name} at desaturate with dissolve")
            else:
                E.emit(f"scene bg {name} with dissolve")
        elif kind == "CG":
            v = val.lower()
            if "shake" in v:
                E.emit("with vpunch")
            elif "red flash" in v:
                E.emit("with redflash")
            elif "darken" in v:
                E.emit("show vignette with dissolve")
            else:
                CGS.add(val); E.emit(f"show cg {val} with dissolve")
        elif kind == "MUSIC":
            E.emit(f'$ cue_music("{esc(val)}")')
        elif kind == "SFX":
            E.emit(f'$ cue_sfx("{esc(val)}")')
        elif kind == "Calendar":
            E.emit(f'$ show_day("{esc(val)}")')
        elif kind == "Notebook":
            E.emit(f'$ note("{esc(val)}")')
        elif kind == "Title card":
            if val.upper().startswith("ENDING"):
                E.emit(f'call ending_card("{esc(val)}")')
            else:
                E.emit(f'call title_card("{esc(val)}")')
        elif kind == "Return to title. Unlocks":
            pass
        else:
            E.emit(f"# [{kind}: {val}]")
    m = re.search(r'Unlocks: "([^"]+)"', p)
    if m:
        E.emit(f'$ unlock_ending("{m[1]}")')
        E.emit("return")

def emit_line(E, p):
    """narration / thought / dialogue paragraph"""
    j = jump_in(p) if re.match(r"^(→ )?.*\b(Go|go|Skip|skip) to\b", p) and len(p) < 120 else None
    if p.startswith("→") or p.startswith("->"):
        body = p.lstrip("→->").strip()
        m = re.match(r"If ([^:]+): (.+)", body)
        if m:
            c = py_cond(m[1])
            E.open(f"if {c}:", "cond")
            emit_line(E, m[2])
            E.close_to(E.depth - 1)
            E.just_inline = True
            return
        for s in parse_effects(body):
            E.emit("$ " + s)
        if j:
            E.emit(f"jump {j}")
        return
    if j and len(p) < 120:
        # pure jump sentence, maybe with leading text before it
        pre = re.split(r"\b(?:Skip|skip|Go|go) to\b", p)[0].strip()
        if pre and not pre.endswith(":"):
            E.emit(f'"{esc(pre)}"')
        E.emit(f"jump {j}")
        return
    if p in ("continue.",):
        return
    m = re.match(r"^\*\*([^*]+?):\*\*\s*(.*)$", p)
    if m:
        name, line = m[1].strip(), m[2]
        d = re.match(r"^\(([^)]*)\)\s*(.*)$", line)
        if d:
            line = "{i}(" + esc(d[1]) + "){/i} " + esc(d[2])
        else:
            line = esc(line)
        who = CHARS.get(name)
        if who:
            E.emit(f'{who} "{line}"')
        else:
            E.emit(f'"{esc(name)}" "{line}"')
        return
    if re.fullmatch(r"\*[^*].*[^*]\*|\*[^*]\*", p) and p.count("*") == 2:
        E.emit(f'th "{esc(p[1:-1])}"')
        return
    E.emit(f'"{esc(p)}"')

GUARD_RE = re.compile(r"^(If\+? [^:]+|Otherwise|All paths continue):\s*(.*)$")

def option_list(p):
    opts = []
    for line in p.split("\n"):
        m = re.match(r"^(\d+)\. (.*)$", line.strip())
        if m:
            txt = m[2]
            txt, _, eff = txt.partition("→")
            cond = None
            c = re.search(r"\(only if ([^)]+)\)", txt)
            if c:
                cond = py_cond(c[1]); txt = txt.replace(c[0], "")
            opts.append({"n": int(m[1]), "text": txt.strip(), "eff": parse_effects(eff), "cond": cond,
                         "jump": jump_in(eff) if eff else None})
    return opts

def convert(src, chap_label, title, next_label):
    E = Emitter(chap_label)
    out = [f"## {title} — generated from the script doc by tools/convert.py. Do not edit by hand;",
           "## fix the script or tools/patches.py and re-run the converter.", "",
           f"label {chap_label}:"]
    paras = para_split(src)
    i = 0
    first_scene = True
    while i < len(paras):
        p = paras[i]
        if p.startswith("# "):
            E.emit(f'call chapter_card("{esc(p[2:])}")')
            i += 1; continue
        if p.startswith("### "):
            E.close_all(); finish_inv(E)
            h = p[4:].strip()
            if h.lower().startswith("ending:"):
                name = h.split(":", 1)[1].strip().split()[0].lower()
                lbl = ENDINGS[name]
                E.emit(f"jump {chap_label}_after_{lbl}")
                E.lines.append("")
                E.lines.append(f"label {lbl}:")
                E.pending_after = getattr(E, "pending_after", []) + [lbl]
            else:
                num, _, rest = h.partition("·")
                lbl = label_for(num)
                for pa in getattr(E, "pending_after", []):
                    E.lines.append(f"label {chap_label}_after_{pa}:"); E.lines.append("    pass")
                E.pending_after = []
                E.lines.append("")
                E.lines.append(f"label {lbl}:")
                parts = [x.strip() for x in rest.split("·")]
                place = parts[0] if parts else ""
                time = parts[1] if len(parts) > 1 else ""
                E.emit(f'$ location_card("{esc(place)}", "{esc(time)}")')
            i += 1; continue
        if p.startswith("Content warning") or p.startswith("[Show the Part 1 summary"):
            i += 1; continue
        # menus
        mm = re.match(r"^\*\*(CHOICE|DEDUCTION|INVESTIGATE|FREE-TIME CHOICE)\*\*(.*)$", p)
        if mm:
            kind = mm[1]
            j = i + 1
            while j < len(paras) and not re.match(r"^\d+\. ", paras[j]):
                j += 1
            opts = option_list(paras[j])
            if kind in ("CHOICE", "DEDUCTION"):
                E.menu_id += 1
                var = f"c_{chap_label}_{E.menu_id}"
                FLAGS.setdefault(var, 0)
                if kind == "DEDUCTION":
                    E.emit('$ deduction_banner()')
                E.emit("menu:")
                for o in opts:
                    cond = f" if {o['cond']}" if o["cond"] else ""
                    E.emit(f'"{esc(o["text"])}"{cond}:', 1)
                    E.emit(f"$ {var} = {o['n']}", 2)
                    for s in o["eff"]:
                        E.emit("$ " + s, 2)
                    if o["jump"]:
                        E.emit(f"jump {o['jump']}", 2)
                E.menus.append({"var": var, "n": len(opts), "depth": E.depth})
                # a numbered menu chosen in the 3.2 west wing scene decides the route
                if chap_label == "chapter3" and E.menu_id == 2:
                    E.emit(f"$ west_route = {var}")
                    FLAGS.setdefault("west_route", 0)
                i = j + 1; continue
            # pick-several loop
            picks = 3
            E.inv = {"opts": opts, "base": 0, "blocks": {}, "cur": None, "after": [], "picks": picks,
                     "lines_before": len(E.lines)}
            i = j + 1
            # optional "After the third pick:" note
            if i < len(paras) and paras[i].startswith("After the third pick"):
                E.inv["after"].append(paras[i].split(":", 1)[1].strip())
                i += 1
            start_inv(E)
            continue
        g = GUARD_RE.match(p)
        if g:
            head, tail = g[1], g[2]
            handle_guard(E, head, tail)
            i += 1; continue
        if "[" in p and TAG_RE.search(p) and TAG_RE.sub("", p).strip() == "" or p.startswith("[Return to title"):
            emit_tags(E, p)
        else:
            emit_line(E, p)
        i += 1
    E.close_all(); finish_inv(E)
    for pa in getattr(E, "pending_after", []):
        E.lines.append(f"label {chap_label}_after_{pa}:"); E.lines.append("    pass")
    if next_label:
        E.lines.append(f"    jump {next_label}")
    else:
        E.lines.append("    return")
    return "\n".join(out + E.lines) + "\n"

# ----------------------------------------------------------- investigation
def opt_key_match(opts, head):
    key = head[3:].strip().lower()
    words = key.split()
    for o in opts:
        t = o["text"].lower()
        if all(w in t for w in words):
            return o
    return None

def start_inv(E):
    inv = E.inv
    n = len(inv["opts"])
    E.menu_id += 1
    inv["var"] = v = f"inv_{E.chap}_{E.menu_id}"
    E.emit(f"$ {v} = set()")
    E.emit(f"while len({v}) < {inv['picks']}:")
    E.emit("menu:", 1)
    inv["base"] = 0
    inv["in_opt"] = False

def finish_inv(E):
    inv = E.inv
    if not inv:
        return
    if inv.get("in_opt"):
        E.close_to(0)
        inv["in_opt"] = False
    E.inv = None
    for a in inv["after"]:
        E.emit(f'"{esc(a)}"')

def handle_guard(E, head, tail):
    inv = E.inv
    if inv:
        o = opt_key_match(inv["opts"], head) if head.startswith("If ") else None
        if o is not None:
            E.close_to(0)
            inv["in_opt"] = False
            leave = o["text"].lower().startswith("leave")
            E.emit(f'"{esc(o["text"])}" if "{o["n"]}" not in {inv["var"]}:', 2)
            inv["in_opt"] = True
            E.emit(f'$ {inv["var"]}.add("{o["n"]}")')
            for s in o["eff"]:
                E.emit("$ " + s)
            if leave:
                E.emit(f'$ {inv["var"]}.update([str(k) for k in range(1, 20)])')
            return
        if head == "All paths continue" and E.depth == 0:
            finish_inv(E)
            return
    if head == "All paths continue":
        if E.depth:
            E.close_to(E.depth - 1)
        return
    if head == "Otherwise":
        if not E.just_inline and E.stack:
            E.close_to(E.depth - 1)
        E.open("else:", "else")
        if tail:
            emit_line(E, tail); E.close_to(E.depth - 1)
            E.just_inline = True
        return
    child = head.startswith("If+ ")
    raw = head[4:].strip() if child else head[3:].strip()
    rawc = raw.split(",")[0].strip()
    nm = re.fullmatch(r"(\d+)(?: or (\d+))?", rawc)
    if nm:
        ns = [int(x) for x in nm.groups() if x]
        menu = None
        while E.menus:
            m = E.menus[-1]
            if max(ns) <= m["n"]:
                menu = m; break
            E.close_to(m["depth"])
            E.menus.pop()
        if menu is None:
            raise SystemExit(f"No menu for guard {head!r} in {E.chap}")
        E.close_to(menu["depth"])
        cond = f"{menu['var']} == {ns[0]}" if len(ns) == 1 else f"{menu['var']} in ({', '.join(map(str, ns))})"
        E.open(f"if {cond}:", "num", menu)
    else:
        cond = py_cond(raw)
        if cond is None:
            raise SystemExit(f"Unknown condition {raw!r} in {E.chap}")
        if E.stack and E.stack[-1]["kind"] == "cond" and not child:
            E.close_to(E.depth - 1)
        E.open(f"if {cond}:", "cond")
    # "If 2: continue." / inline guard text
    if tail and tail != "continue.":
        emit_line(E, tail)
        E.close_to(E.depth - 1)
        E.just_inline = True
    # else-frame after an else: Otherwise frames behave as containers
    if E.stack and E.stack[-1]["kind"] == "else":
        pass

# ------------------------------------------------------------------ main
def main(src_dir, game_dir):
    os.makedirs(game_dir, exist_ok=True)
    texts = {}
    for key, _, _ in CHAPTERS:
        s = open(os.path.join(src_dir, key + ".md"), encoding="utf-8").read()
        s = re.sub(r"\\\s*$", "", s, flags=re.M)
        s = re.sub(r"[ \t]+\n", "\n", s)
        s = re.sub(r"\n{3,}", "\n\n", s)
        texts[key] = s
    for ch, old, new in PATCHES:
        cnt = texts[ch].count(old)
        if cnt != 1:
            raise SystemExit(f"patch for {ch} matched {cnt} times: {old[:60]!r}")
        texts[ch] = texts[ch].replace(old, new)
    for idx, (key, lbl, title) in enumerate(CHAPTERS):
        nxt = CHAPTERS[idx + 1][1] if idx + 1 < len(CHAPTERS) else "part1_end"
        rpy = convert(texts[key], lbl, title, nxt)
        # Lines too long for one textbox become two (tools/split_lines.py).
        rpy, _ = split_rpy(rpy)
        # Clues sit just before their line (see game/notebook.rpy).
        rpy = place_clues(rpy)
        out = os.path.join(game_dir, f"{lbl}.rpy")
        # A chapter that has been staged by hand (the Prologue) says HAND-BUILT
        # in its first line; leave it alone.
        if os.path.exists(out) and "HAND-BUILT" in open(out, encoding="utf-8").readline():
            continue
        open(out, "w", encoding="utf-8").write(rpy)
    # variables
    v = ["## Story variables — generated by tools/convert.py.", ""]
    for n in sorted(NUMERIC):
        v.append(f"default {n} = 0")
    for n, val in sorted(FLAGS.items()):
        if n in NUMERIC:
            continue
        v.append(f"default {n} = {val!r}")
    open(os.path.join(game_dir, "variables.rpy"), "w").write("\n".join(v) + "\n")
    json.dump({"bgs": sorted(BGS), "cgs": sorted(CGS), "numeric": sorted(NUMERIC)},
              open(os.path.join(game_dir, "..", "tools", "assets.json"), "w"), indent=1)
    # images
    img = ["## Placeholder art — generated by tools/convert.py.",
           "## Drop a real file at game/images/bg/<name>.png (or .jpg/.webp) and it replaces the placeholder.", ""]
    for b in sorted(BGS):
        img.append(f'image bg {b} = placeholder_bg("{b}")')
    for c in sorted(CGS):
        img.append(f'image cg {c} = placeholder_cg("{c}")')
    open(os.path.join(game_dir, "images.rpy"), "w").write("\n".join(img) + "\n")
    # How many clues the story holds, for "Clues found: x of N".
    story = [os.path.join(game_dir, f) for f in ("prologue.rpy",) + tuple("chapter%d.rpy" % i for i in range(1, 6))]
    total = count_clues([p for p in story if os.path.exists(p)])
    open(os.path.join(game_dir, "clues.rpy"), "w").write(
        "## Generated by tools/convert.py: number of clues in the story.\ndefine CLUE_TOTAL = %d\n" % total)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

"""Split say-lines that would overflow the textbox into two (or more) lines.

Measures each line in the dialogue font (Crimson Text 28 px, 980 px wide,
the say_dialogue style) and, when it wraps to more than MAX_LINES lines,
splits it at sentence ends, never inside {tags} or a quotation.

    python3 tools/split_lines.py game/prologue.rpy [more.rpy ...]   (in place)
convert.py calls split_rpy() on every generated chapter.
"""
import os, re, sys
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = ImageFont.truetype(os.path.join(HERE, "..", "game", "fonts", "CrimsonText-Regular.ttf"), 28)
WIDTH, MAX_LINES = 980, 3

def _speakers():
    src = open(os.path.join(HERE, "..", "game", "characters.rpy"), encoding="utf-8").read()
    return set(re.findall(r"^define (\w+)\s*=\s*Character", src, re.M))

SPEAKERS = _speakers()
SAY = re.compile(r'^(\s*)(?:(\w+) )?"((?:[^"\\]|\\.)*)"\s*$')
TAG = re.compile(r"\{[^{}]*\}")

def n_lines(text):
    plain = TAG.sub("", text).replace('\\"', '"')
    lines, cur = 1, ""
    for w in plain.split():
        t = (cur + " " + w).strip()
        if FONT.getlength(t) > WIDTH and cur:
            lines += 1; cur = w
        else:
            cur = t
    return lines

def _balanced(chunk):
    if chunk.count("{i}") != chunk.count("{/i}") or chunk.count("{b}") != chunk.count("{/b}"):
        return False
    if chunk.count('\\"') % 2 or chunk.count("“") != chunk.count("”"):
        return False
    return True

def split_text(text):
    """Return a list of chunks, each fitting MAX_LINES, or [text] if it can't be split cleanly."""
    if n_lines(text) <= MAX_LINES:
        return [text]
    cuts = [m.end() for m in re.finditer(r'(?<=[.!?…])(?:\\"|”)?\s+(?=\S)', text)]
    cuts = [c for c in cuts if _balanced(text[:c].rstrip())]
    if not cuts:
        return [text]
    # best single cut: both halves fit, halves as even as possible
    best = None
    for c in cuts:
        a, b = text[:c].rstrip(), text[c:].lstrip()
        if n_lines(a) <= MAX_LINES and n_lines(b) <= MAX_LINES:
            score = abs(len(a) - len(b))
            if best is None or score < best[0]:
                best = (score, a, b)
    if best:
        return [best[1], best[2]]
    # otherwise take the latest cut whose first part fits, and recurse on the rest
    for c in reversed(cuts):
        a = text[:c].rstrip()
        if n_lines(a) <= MAX_LINES:
            rest = split_text(text[c:].lstrip())
            return [a] + rest
    return [text]

def split_rpy(src):
    out, n = [], 0
    for line in src.split("\n"):
        m = SAY.match(line)
        if m and (m.group(2) is None or m.group(2) in SPEAKERS):
            ind, who, text = m.group(1), m.group(2), m.group(3)
            parts = split_text(text)
            if len(parts) > 1:
                n += 1
                for p in parts:
                    out.append('%s%s"%s"' % (ind, (who + " ") if who else "", p))
                continue
        out.append(line)
    return "\n".join(out), n

if __name__ == "__main__":
    for path in sys.argv[1:]:
        s = open(path, encoding="utf-8").read()
        s2, n = split_rpy(s)
        open(path, "w", encoding="utf-8").write(s2)
        print(path, "split", n, "lines")


NOTE = re.compile(r'^(\s*)\$ (?:note|clue)\((.*)\)\s*$')

def place_clues(src):
    """Turn `$ note("...")` after a clue's line into `$ clue("...")` just before it,
    so the clue is live while its line is on screen."""
    lines = src.split("\n")
    out = []
    for line in lines:
        m = NOTE.match(line)
        if m:
            ind = m.group(1)
            call = "%s$ clue(%s)" % (ind, m.group(2))
            # previous say line at the same indent, skipping blanks
            j = len(out) - 1
            while j >= 0 and not out[j].strip():
                j -= 1
            pm = SAY.match(out[j]) if j >= 0 else None
            if pm and pm.group(1) == ind and (pm.group(2) is None or pm.group(2) in SPEAKERS):
                out.insert(j, call)
                continue
            out.append(call)
            continue
        out.append(line)
    return "\n".join(out)

def count_clues(paths):
    return sum(len(re.findall(r'^\s*\$ clue\(', open(p, encoding="utf-8").read(), re.M)) for p in paths)

"""Works out the formulas in spec/instrument.toml, the way a spreadsheet does, and hands the same formulas to the 3D model.

A value that starts with "= " is a formula, such as "= metal_width - 0.4 mm". It is written in the 3D tool's own language, so one line
serves the pages, the drawings and the model. A name alone is a value in the same table; a dotted name starts from the top of the
file, and an entry of a list goes by its id (back.sockets.mic.x). A size typed in a formula carries its unit: 5 mm, 30 deg.
how_many(face.knobs.places) counts a list; the 3D tool has no such word, so no shape may use it.
In words, {body.height} stands for that value and {keys.sharp_above_naturals - keys.travel} for a sum of some; {body.weight:0} rounds it,
and {tracks.count:word} spells it out. The owner's own words are never filled in."""
import ast
import math
import re

DEG = math.pi / 180
UNIT = {"mm": 1.0, "deg": DEG}
CALLS = {"cos": math.cos, "sin": math.sin, "tan": math.tan, "sqrt": math.sqrt, "abs": abs, "min": min, "max": max, "atan2": math.atan2,
         "acos": math.acos, "asin": math.asin, "atan": math.atan, "floor": math.floor, "ceil": math.ceil, "round": round, "how_many": len}
WORDS = {"mm", "deg", "pi"} | set(CALLS) | {"row", "plot"}
COUNTS = {"lights", "windows", "count", "bars", "beats", "grooves", "sharp_after_white", "lines", "copies", "ways", "first", "last", "quarters", "number"}
KEPT = {"quote", "asked", "shape", "text", "each_white_key", "each_sharp", "each_of_the_eight", "each_knob", "never"}      # not filled in here
IN_WORDS = re.compile(r"\{([a-z_(][\w.,()\[\] +*/-]*?)(?::(\d|word|Word))?\}")
A_PATH = re.compile(r"[a-z_]\w*(?:\.\w+)*(?:\[\d+\])*")
SPELLED = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split()


def is_formula(v):
    return isinstance(v, str) and v.startswith("= ")


def is_angle(path):
    return path.endswith("degrees")


def tidy(x):
    """A worked-out number without the last digits' noise: 8.8, not 8.799999999999999."""
    if isinstance(x, (list, tuple)):
        return [tidy(v) for v in x]
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return x
    x = round(x, 6)
    return int(x) if x == int(x) else x


def step(table, key):
    """One step down a path: a key of a table, or the entry of a list that goes by that id."""
    if isinstance(table, dict) and key in table:
        return table[key]
    if isinstance(table, list):
        for v in table:
            if isinstance(v, dict) and v.get("id") == key:
                return v
    raise KeyError(key)


def look(spec, path):
    v = spec
    for k in path.split("."):
        v = step(v, k)
    return v


class Sheet:
    """The spec as a sheet of values and formulas, each worked out once, in whatever order they need one another."""

    def __init__(self, spec):
        self.spec, self.done, self.open = spec, {}, []
        self.functions = {k: self.function(v) for k, v in spec.get("formulas", {}).items() if k != "decisions"}

    # ---- names
    def path(self, name, home):
        """A name alone belongs to the same table; a dotted one starts from the top."""
        return name if "." in name or not home else f"{home}.{name}"

    def value(self, path):
        """What stands at a path, worked out. Angles come out in radians, since that is what cos and sin take."""
        if path not in self.done:
            if path in self.open:
                raise SystemExit("these sizes go round in a circle: " + " -> ".join(self.open + [path]))
            try:
                raw = look(self.spec, path)
            except KeyError:
                raise SystemExit(f"a formula names {path}, which the spec does not have" + (f" (in {self.open[-1]})" if self.open else ""))
            self.open.append(path)
            v = self.work(raw[2:], path.rpartition(".")[0]) if is_formula(raw) else self.list(raw, path) if isinstance(raw, list) else raw
            self.open.pop()
            if isinstance(v, (str, dict)):
                raise SystemExit(f"a formula names {path}, which is no number")
            self.done[path] = v if is_formula(raw) or not is_angle(path) else v * DEG
        return self.done[path]

    def list(self, raw, path):
        return [self.list(v, path) if isinstance(v, list) else self.work(v[2:], path.rpartition(".")[0]) if is_formula(v) else v for v in raw]

    # ---- working out
    def function(self, text):
        m = re.fullmatch(r"formula\(((?:\w+, )+)is: (.*)\)", text.strip(), re.S)
        if not m:
            raise SystemExit(f"this is no formula(a, b, is: ...): {text}")
        return m[1].strip(" ,").split(", "), m[2]

    @staticmethod
    def python(text):
        """The 3D tool's language as Python reads it: units become factors, and from: becomes from_=."""
        t = re.sub(r"(?<![\w.])(\d+(?:\.\d+)?)\s*(mm|deg)\b", r"(\1*_\2)", text)
        return re.sub(r"\b(from|to|count|at)\s*:", r"\1_=", t).strip()

    def work(self, text, home, own=None):
        try:
            tree = ast.parse(self.python(text), mode="eval").body
        except SyntaxError as e:
            raise SystemExit(f"cannot read this formula: {text} ({e.msg})")
        return self.walk(tree, home, own or {})

    def walk(self, n, home, own):
        go = lambda x: self.walk(x, home, own)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.List):
            return [go(x) for x in n.elts]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            return -go(n.operand) if isinstance(n.op, ast.USub) else go(n.operand)
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            a, b = go(n.left), go(n.right)
            return a + b if isinstance(n.op, ast.Add) else a - b if isinstance(n.op, ast.Sub) else a * b if isinstance(n.op, ast.Mult) else a / b
        if isinstance(n, ast.Subscript):
            return go(n.value)[int(go(n.slice))]
        if isinstance(n, (ast.Name, ast.Attribute)):
            name = ast.unparse(n)
            if name in own:
                return own[name]
            if name in ("_mm", "_deg"):
                return UNIT[name[1:]]
            return math.pi if name == "pi" else self.value(self.path(name, home))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            f, more = n.func.id, {k.arg: k.value for k in n.keywords}
            if f == "plot":
                count, a, b = int(go(more["count_"])), go(more["from_"]), go(more["to_"])
                return [self.walk(more["at_"], home, own | {n.args[0].id: a + (b - a) * i / max(count - 1, 1)}) for i in range(count)]
            if f == "row":
                count, a, b = int(go(more["count_"])), go(more["from_"]), go(more["to_"])
                return [[p + (q - p) * i / max(count - 1, 1) for p, q in zip(a, b)] for i in range(count)]
            if f in CALLS:
                return CALLS[f](*(go(x) for x in n.args))
            if f in self.functions:
                names, body = self.functions[f]
                return self.work(body, "formulas", dict(zip(names, (go(x) for x in n.args), strict=True)))
        raise SystemExit(f"a formula can't do this: {ast.unparse(n)}")

    # ---- the whole spec
    def fill(self):
        """Puts every formula's result in its place. The words that quote them come after, with words()."""
        def out(v, path):
            """Back to the spec's own units: degrees where the name says so."""
            turn = lambda x: [turn(y) for y in x] if isinstance(x, list) else x / DEG
            return tidy(turn(v) if is_angle(path) else v)

        def sums(t, path, named=True):
            """Named: there is a path to this table. An entry of a list without an id has none, so its formulas use dotted names only."""
            for k, v in (t.items() if isinstance(t, dict) else enumerate(t)):
                here = f"{path}.{k}" if path and isinstance(t, dict) else str(k) if isinstance(t, dict) else f"{path}.{v['id']}" if isinstance(v, dict) and "id" in v else path
                if path == "" and k == "formulas":
                    continue
                if is_formula(v):
                    new[id(t), k] = (t, out(self.value(here) if isinstance(t, dict) and named else self.work(v[2:], path.rpartition(".")[0]), here))
                elif isinstance(v, (dict, list)):
                    sums(v, here, named and (isinstance(v, list) or isinstance(t, dict) or "id" in v))
        new = {}
        sums(self.spec, "")
        for (_, k), (t, v) in new.items():
            t[k] = v
        return self.spec


def number(x, places=None):
    """A number in words: 47.8, 1,264, or rounded to so many places."""
    if isinstance(x, (list, tuple)):
        return " x ".join(number(v, places) for v in x)
    return f"{x:,.{places}f}" if places is not None else f"{x:,.4f}".rstrip("0").rstrip(".") if isinstance(x, float) else f"{x:,}" if isinstance(x, int) else str(x)


def quoted(spec, what, form=None):
    """What {what:form} stands for: a value, or a sum of some, written out."""
    if A_PATH.fullmatch(what):
        path, *at = re.split(r"[\[\]]+", what.rstrip("]"))
        v = look(spec, path)
        for i in at:
            v = v[int(i)]
        if isinstance(v, dict):
            raise KeyError(what)
    else:
        v = tidy(Sheet(spec).work(what, ""))
    if form in ("word", "Word"):
        w = SPELLED[v] if isinstance(v, int) and 0 <= v < len(SPELLED) else number(v)
        return w.capitalize() if form == "Word" else w
    return number(v, None if form is None else int(form))


def filled(spec, text):
    """Words with the numbers they quote."""
    def put(m):
        try:
            return quoted(spec, m[1], m[2])
        except KeyError:
            raise SystemExit(f"these words quote {m[0]}, which the spec does not have: {text[:100]}")
    return IN_WORDS.sub(put, text)


def words(spec, t):
    """Fills in every sentence of the spec, twice, since a sentence may quote one that quotes a number."""
    for _ in range(2):
        stack = [t]
        while stack:
            x = stack.pop()
            for k, v in (list(x.items()) if isinstance(x, dict) else list(enumerate(x))):
                if k in KEPT:
                    continue
                if isinstance(v, str) and "{" in v:
                    x[k] = filled(spec, v)
                elif isinstance(v, (dict, list)):
                    stack.append(v)


# ---------------------------------------------------------------------------------------------- the same sizes for the 3D model
NAME = re.compile(r"(?<![\w.\"#])([a-z_]\w*(?:\.\w+)*)(?=(\s*[:(])?)")
SIZE = re.compile(r"\bsizes\.([a-z_]\w*(?:\.\w+)*)")


def flat(path):
    return path.replace(".", "_")


def names(text, home, own=()):
    """Every path that a formula names, as (what stands in the text, its path)."""
    var = set(own) | set(re.findall(r"\bplot\((\w+),", text)) | {v for m in re.findall(r"\bformula\(((?:\w+, )+)is:", text) for v in m.strip(" ,").split(", ")}
    out = []
    for m in NAME.finditer(text):
        after = (m[2] or "").strip()
        if m[1] in WORDS or m[1] in var or after or m[1] == "formula":
            continue
        out.append((m.start(1), m.end(1), m[1] if "." in m[1] or not home else f"{home}.{m[1]}"))
    return out


def renamed(text, home, to):
    """A formula with every name written the way another file knows it."""
    for a, b, path in reversed(names(text, home)):
        text = text[:a] + to(path) + text[b:]
    return text


def calls(text, functions):
    return [f for f in functions if re.search(rf"\b{f}\(", text)]


def written(v, path):
    """A typed number in the 3D tool's language, with its unit."""
    if isinstance(v, list):
        return "[" + ", ".join(written(x, path) for x in v) + "]"
    if is_formula(v):
        return renamed(v[2:], path.rpartition(".")[0], flat)
    n = f"{v:.6f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)
    return n if path.rpartition(".")[2] in COUNTS else f"{n} {'deg' if is_angle(path) else 'mm'}"


def label(path):
    """What the slider on the 3D page is called."""
    top, _, rest = path.partition(".")
    return f"{top.capitalize()}: {rest.replace('_', ' ').replace('.', ', ')}".replace(" degrees", "")


def sheet(raw, texts):
    """The 3D model's sheet of sizes: every size that some shape uses, and what those rest on, with the formulas still formulas.
    So on the 3D page too, moving one size moves all that follows from it."""
    functions = {k: v for k, v in raw.get("formulas", {}).items() if k != "decisions"}
    order, seen, lines = [], set(), {}

    def need(path):
        if path in seen:
            return
        seen.add(path)
        if path.startswith("formulas."):
            text = functions[path[9:]]
            rests = [p for _, _, p in names(text, "")]
        else:
            v = look(raw, path)
            text = v[2:] if is_formula(v) else " ".join(x[2:] for x in flatten(v) if is_formula(x)) if isinstance(v, list) else ""
            rests = [p for _, _, p in names(text, path.rpartition(".")[0])]
        for p in rests + [f"formulas.{f}" for f in calls(text, functions)]:
            need(p)
        order.append(path)
    for t in texts:
        for p in SIZE.findall(t):
            need(p)
        for f in calls(t, functions):
            for _, _, p in names(functions[f], ""):
                need(p)
    for path in order:
        if path.startswith("formulas."):
            lines[path[9:]] = f"let {path[9:]} = {renamed(functions[path[9:]], '', flat)}"
            continue
        v, name = look(raw, path), flat(path)
        if name in lines:
            raise SystemExit(f"two sizes would both be called {name} in the 3D model")
        if is_formula(v) or isinstance(v, list):
            lines[name] = f"let {name} = {written(v, path)}"
        elif isinstance(v, bool) or not isinstance(v, (int, float)):
            raise SystemExit(f"a shape uses sizes.{path}, which is no number")
        else:
            kind = ": count" if path.rpartition(".")[2] in COUNTS else ""
            lines[name] = f'param {name}{kind} = {written(v, path)} "{label(path)}"'
    return list(lines.values())


def flatten(v):
    return [y for x in v for y in flatten(x)] if isinstance(v, list) else [v]


def for_shape(raw, text):
    """A shape's own lines as the 3D tool reads them: sizes.keys.travel becomes sizes.keys_travel, and a shared formula that it uses is written out above."""
    functions = {k: v for k, v in raw.get("formulas", {}).items() if k != "decisions"}
    mine = [f"  let {f} = {renamed(functions[f], '', lambda p: 'sizes.' + flat(p))}" for f in calls(text, functions)]
    for p in SIZE.findall(text):
        try:
            look(raw, p)
        except KeyError:
            raise SystemExit(f"a shape uses sizes.{p}, which the spec does not have")
    return mine, SIZE.sub(lambda m: "sizes." + flat(m[1]), text)

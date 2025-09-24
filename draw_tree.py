from typing import Any, List, Dict, Tuple
try:
    import matplotlib.pyplot as plt
    HAVE_MPL = True
except Exception:
    HAVE_MPL = False

def node_label(n: Any) -> str:
    tname = type(n).__name__
    if tname == "Program": return "Program"
    if tname == "Let":     return "Let"
    if tname == "Assign":  return "Assign"
    if tname == "If":      return "If"
    if tname == "While":   return "While"
    if tname == "Return":  return "Return"
    if tname == "Block":   return "Block"
    if tname == "Call":    return "Call"
    if tname == "Index":   return "Index"
    if tname == "BinOp":   return f"BinOp('{getattr(n, 'op', '?')}')"
    if tname == "Var":     return f"Id({getattr(n, 'name', '?')})"
    if tname == "Num":     return f"Num({getattr(n, 'value', '?')})"
    if tname == "Bool":
        v = getattr(n, "value", None)
        return f"Bool({str(v).lower()})" if isinstance(v, bool) else "Bool(?)"
    return tname

def children(n: Any) -> List[Any]:
    tname = type(n).__name__
    if tname == "Program": return list(getattr(n, "body", []))
    if tname == "Let":     return [getattr(n, "lhs", None), getattr(n, "init", None)]
    if tname == "Assign":  return [getattr(n, "target", None), getattr(n, "value", None)]
    if tname == "If":
        lst = [getattr(n, "test", None), getattr(n, "then", None)]
        other = getattr(n, "otherwise", None)
        if other is not None: lst.append(other)
        return lst
    if tname == "While":   return [getattr(n, "test", None), getattr(n, "body", None)]
    if tname == "Return":
        v = getattr(n, "value", None)
        return [v] if v is not None else []
    if tname == "Block":   return list(getattr(n, "body", []))
    if tname == "Call":    return [getattr(n, "callee", None)] + list(getattr(n, "args", []))
    if tname == "Index":   return [getattr(n, "target", None), getattr(n, "index", None)]
    if tname == "BinOp":   return [getattr(n, "left", None), getattr(n, "right", None)]
    if hasattr(n, "__dict__"):
        out = []
        for k, v in n.__dict__.items():
            if k in ("line","col","op","name","value"):
                continue
            if isinstance(v, list):
                out.extend(v)
            elif v is not None:
                out.append(v)
        return out
    return []

def _compute_layout(n: Any, x0=0.0, y0=0.0, y_spacing=1.6) -> Tuple[Dict[int,Tuple[float,float]], float]:
    ch = [c for c in children(n) if c is not None]
    if not ch:
        return ({id(n): (x0, y0)}, 1.0)
    pos = {}
    widths = []
    subs = []
    for c in ch:
        subpos, w = _compute_layout(c, 0, 0, y_spacing)
        pos.update(subpos)
        widths.append(w)
        subs.append(c)
    total_w = sum(widths) + (len(widths)-1)*0.8
    cur_x = x0 - total_w/2.0
    def shift(node, dx, dy):
        x, y = pos[id(node)]
        pos[id(node)] = (x + dx, y + dy)
        for cc in children(node):
            if cc is not None:
                shift(cc, dx, dy)
    for c, w in zip(subs, widths):
        cx = cur_x + w/2.0
        shift(c, cx, y0 - y_spacing)
        cur_x += w + 0.8
    pos[id(n)] = (x0, y0)
    return pos, total_w

def draw_tree(root: Any, filename: str, figsize=(10,7), dpi: int = 160):
    if not HAVE_MPL:
        raise RuntimeError("matplotlib não disponível")
    pos, _ = _compute_layout(root, 0.0, 0.0)
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_axis_off()
    def draw_edges(node: Any):
        x, y = pos[id(node)]
        for c in children(node):
            if c is None: continue
            xc, yc = pos[id(c)]
            ax.plot([x, xc], [y-0.05, yc+0.05])
            draw_edges(c)
    def draw_nodes(node: Any):
        x, y = pos[id(node)]
        bbox = dict(boxstyle="round,pad=0.3", fc="white", ec="black", lw=1)
        ax.text(x, y, node_label(node), ha="center", va="center", bbox=bbox, fontsize=10)
        for c in children(node):
            if c is not None:
                draw_nodes(c)
    draw_edges(root)
    draw_nodes(root)
    xs = [xy[0] for xy in pos.values()]
    ys = [xy[1] for xy in pos.values()]
    pad = 1.2
    ax.set_xlim(min(xs)-pad, max(xs)+pad)
    ax.set_ylim(min(ys)-pad, max(ys)+pad)
    plt.tight_layout()
    plt.savefig(filename, dpi=dpi, bbox_inches="tight")
    plt.close(fig)

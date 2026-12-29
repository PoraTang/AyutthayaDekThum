"""Road network for the quest guide: joins every road, bridge and tunnel into one graph of (nodes, edges)."""
import math
def _hit(a, b, c, d):
    """Point where segments ab and cd cross, or None."""
    r, s = (b[0]-a[0], b[1]-a[1]), (d[0]-c[0], d[1]-c[1]); k = r[0]*s[1] - r[1]*s[0]
    if abs(k) < 1e-9: return None
    q = (c[0]-a[0], c[1]-a[1]); t = (q[0]*s[1] - q[1]*s[0]) / k; u = (q[0]*r[1] - q[1]*r[0]) / k
    return (a[0] + r[0]*t, a[1] + r[1]*t) if -1e-6 <= t <= 1 + 1e-6 and -1e-6 <= u <= 1 + 1e-6 else None
def project(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; l = dx*dx + dy*dy; t = 0 if l == 0 else min(1, max(0, ((p[0]-a[0])*dx + (p[1]-a[1])*dy) / l)); return (a[0] + dx*t, a[1] + dy*t)
def graph(segs, blocked, snap=8.0):
    """segs: [(p, q)] in studs. blocked(p, q) tells whether a joining line would cross water. Returns nodes, edges, joins."""
    cuts = [[a, b] for a, b in segs]
    for i, (a, b) in enumerate(segs):
        for j in range(i):
            c, d = segs[j]; x = _hit(a, b, c, d)
            if x: cuts[i].append(x); cuts[j].append(x)
        for p in (a, b):                      # an end that nearly touches another road joins it
            for j, (c, d) in enumerate(segs):
                if j != i:
                    x = project(p, c, d)
                    if math.dist(p, x) < snap: cuts[j].append(x)
    nodes, edges = [], set()
    def node(p):
        for i, n in enumerate(nodes):
            if math.dist(n, p) < snap: return i
        nodes.append(p); return len(nodes) - 1
    for (a, b), pts in zip(segs, cuts):
        ids = [node(p) for p in sorted(pts, key=lambda p: math.dist(a, p))]
        for i, j in zip(ids, ids[1:]):
            if i != j: edges.add((min(i, j), max(i, j)))
    joins = []
    while True:                               # link separate pieces with the shortest dry line
        comp = list(range(len(nodes)))
        def root(i):
            while comp[i] != i: i = comp[i]
            return i
        for i, j in edges: comp[root(i)] = root(j)
        groups = {root(i) for i in range(len(nodes))}
        if len(groups) == 1: return nodes, sorted(edges), joins
        best = min(((math.dist(nodes[i], nodes[j]) + (1e5 if blocked(nodes[i], nodes[j]) else 0), i, j) for i in range(len(nodes)) for j in range(i) if root(i) != root(j)))
        edges.add((best[2], best[1])); joins.append((best[0], nodes[best[1]], nodes[best[2]]))

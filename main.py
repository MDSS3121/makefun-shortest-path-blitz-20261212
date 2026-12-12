import os
from heapq import heappop, heappush


def main():
    names = os.listdir("/input")
    name = next((x for x in names if x.endswith(".in")), names[0])
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/input", name), "rb") as f:
        a = list(map(int, f.read().split()))
    if not a:
        answers = []
    else:
        n, m, q = a[0], a[1], a[2]
        adj = [[] for _ in range(n)]
        p = 3
        for _ in range(m):
            adj[a[p]].append((a[p + 1], a[p + 2]))
            p += 3
        groups = {}
        for i in range(q):
            s, t = a[p], a[p + 1]
            p += 2
            groups.setdefault(s, {}).setdefault(t, []).append(i)
        answers = [-1] * q
        inf = 1 << 62
        many_sources = len(groups) > 8
        for s, need in groups.items():
            same = need.pop(s, None)
            if same is not None:
                for i in same:
                    answers[i] = 0
            if not need or m == 0:
                continue
            remaining = len(need)
            heap = [(0, s)]
            if many_sources:
                dist = {s: 0}
                while heap:
                    d, u = heappop(heap)
                    if d != dist.get(u, inf):
                        continue
                    idxs = need.pop(u, None)
                    if idxs is not None:
                        for i in idxs:
                            answers[i] = d
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist.get(v, inf):
                            dist[v] = nd
                            heappush(heap, (nd, v))
            else:
                dist = [inf] * n
                dist[s] = 0
                while heap:
                    d, u = heappop(heap)
                    if d != dist[u]:
                        continue
                    idxs = need.pop(u, None)
                    if idxs is not None:
                        for i in idxs:
                            answers[i] = d
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            heappush(heap, (nd, v))
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        if answers:
            f.write("\n".join(map(str, answers)) + "\n")


if __name__ == "__main__":
    main()

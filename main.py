import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n = nums[0]
    if n <= 1:
        return "0"
    need = n - 1
    it = iter(nums[2:])
    edges = [
        (w << 32) | (u << 16) | v
        for u, v, w in zip(it, it, it)
        if u != v
    ]
    if len(edges) < need:
        return "-1"
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break
    return str(total) if taken == need else "-1"


def main():
    names = [f for f in os.listdir("/input") if f.endswith(".in")]
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    ans = solve(data)
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write(ans)


if __name__ == "__main__":
    main()

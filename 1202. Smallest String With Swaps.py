from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        # Find with path compression
        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        # Union by rank
        def union(i: int, j: int) -> None:
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                if rank[root_i] > rank[root_j]:
                    parent[root_j] = root_i
                elif rank[root_i] < rank[root_j]:
                    parent[root_i] = root_j
                else:
                    parent[root_j] = root_i
                    rank[root_i] += 1

        # 1. Connect all swappable index pairs
        for a, b in pairs:
            union(a, b)

        # 2. Group characters by their connected component root
        components = defaultdict(list)
        for i, char in enumerate(s):
            components[find(i)].append(char)

        # 3. Sort characters in reverse order for O(1) popping from the end
        for root in components:
            components[root].sort(reverse=True)

        # 4. Build the smallest string
        res = []
        for i in range(n):
            root = find(i)
            res.append(components[root].pop())

        return "".join(res)

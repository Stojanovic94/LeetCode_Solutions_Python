class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]
        item_degree = [0] * n
        group_degree = [0] * m
        for item, requirements in enumerate(beforeItems):
            current = group[item]
            for previous in requirements:
                other = group[previous]
                if other == current:
                    item_graph[previous].append(item)
                    item_degree[item] += 1
                else:
                    group_graph[other].append(current)
                    group_degree[current] += 1
        def order(graph, degree):
            queue = [i for i, count in enumerate(degree) if count == 0]
            for node in queue:
                for other in graph[node]:
                    degree[other] -= 1
                    if degree[other] == 0:
                        queue.append(other)
            return queue if len(queue) == len(graph) else []
        groups = order(group_graph, group_degree)
        items = order(item_graph, item_degree)
        if not groups or not items:
            return []
        buckets = [[] for _ in range(m)]
        for item in items:
            buckets[group[item]].append(item)
        return [item for identifier in groups for item in buckets[identifier]]
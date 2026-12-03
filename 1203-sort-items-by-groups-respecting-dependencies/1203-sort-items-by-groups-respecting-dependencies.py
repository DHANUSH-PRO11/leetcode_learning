from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        next_group_id = m
        for item in range(n):
            if group[item] == -1:
                group[item] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: List[List[int]] = [[] for _ in range(n)]
        item_in_degree = [0] * n

        group_graph: List[set[int]] = [set() for _ in range(total_groups)]
        group_in_degree = [0] * total_groups

        for curr_item in range(n):
            curr_group = group[curr_item]
            for prev_item in beforeItems[curr_item]:
                item_graph[prev_item].append(curr_item)
                item_in_degree[curr_item] += 1

                prev_group = group[prev_item]
                if prev_group != curr_group and curr_group not in group_graph[prev_group]:
                    group_graph[prev_group].add(curr_group)
                    group_in_degree[curr_group] += 1

        group_order = self._topo_sort(
            nodes=range(total_groups),
            adj=group_graph,
            in_degree=group_in_degree,
        )
        if not group_order:
            return []

        item_order = self._topo_sort(
            nodes=range(n),
            adj=item_graph,
            in_degree=item_in_degree,
        )
        if len(item_order) != n:
            return []

        grouped_items: dict[int, List[int]] = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: List[int] = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result

    def _topo_sort(self, nodes, adj, in_degree: List[int]) -> List[int]:
        ready = deque(node for node in nodes if in_degree[node] == 0)
        order: List[int] = []

        while ready:
            curr = ready.popleft()
            order.append(curr)
            for nxt in adj[curr]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    ready.append(nxt)

        return order if len(order) == len(in_degree) else []
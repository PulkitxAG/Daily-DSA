from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1
        start = pairs[0][0]
        for node in graph:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break
        stack = [start]
        path = []
        while stack:
            node = stack[-1]
            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
        path.reverse()
        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])
        return ans
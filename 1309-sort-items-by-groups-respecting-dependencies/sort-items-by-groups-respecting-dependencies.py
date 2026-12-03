from collections import deque
class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]
        itemIndegree = [0] * n
        groupIndegree = [0] * m
        for i in range(n):
            for prev in beforeItems[i]:
                itemGraph[prev].append(i)
                itemIndegree[i] += 1
                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1
        def topoSort(graph, indegree):
            q = deque()
            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)
            result = []
            while q:
                node = q.popleft()
                result.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)
            if len(result) == len(indegree):
                return result
            return []
        itemOrder = topoSort(itemGraph, itemIndegree)
        if not itemOrder:
            return []
        groupOrder = topoSort(groupGraph, groupIndegree)
        if not groupOrder:
            return []
        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)
        answer = []
        for g in groupOrder:
            answer.extend(groupItems[g])
        return answer
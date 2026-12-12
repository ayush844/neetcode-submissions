class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses

        graph = [[] for _ in range(n)]
        inDegree = [0 for _ in range(n)]

        for toTake, firstTake in prerequisites:
            graph[firstTake].append(toTake)
            inDegree[toTake]+=1

        queue = deque()

        for i in range(n):
            if inDegree[i] == 0:
                queue.append(i)

        count = 0

        while queue:

            curr = queue.popleft()

            count+=1

            for neighour in graph[curr]:
                inDegree[neighour]-=1

                if inDegree[neighour] == 0:
                    queue.append(neighour)


        return count == n
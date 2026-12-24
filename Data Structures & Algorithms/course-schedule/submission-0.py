class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            graph[course].append(prereq)

        visited = set()
        rec_stack = set()

        def dfs(course):
            if course in rec_stack:
                return False
            if course in visited:
                return True

            visited.add(course)
            rec_stack.add(course)

            for prereq in graph[course]:
                if not dfs(prereq):
                    return False

            rec_stack.remove(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True

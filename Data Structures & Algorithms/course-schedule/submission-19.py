from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj: dict[int, list[int]] = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            adj[prereq].append(course)

        # 0 = unvisited, 1 = visiting (on current path), 2 = visited (safe)
        state = [0] * numCourses

        def dfs(curr: int) -> bool:
            if state[curr] == 1:
                return False  # Cycle detected
            if state[curr] == 2:
                return True   # Already verified cycle-free

            state[curr] = 1
            for nxt in adj[curr]:
                if not dfs(nxt):
                    return False

            state[curr] = 2
            return True

        for course in range(numCourses):
            if state[course] == 0:
                if not dfs(course):
                    return False

        return True
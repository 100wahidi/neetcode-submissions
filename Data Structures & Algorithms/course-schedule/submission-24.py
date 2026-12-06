class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        H = {i:[] for i in range(numCourses)}
        for i in range(len(prerequisites)):
            prev, nxt = prerequisites[i]
            H[prev].append(nxt)

        state=set()
        def DFS(course):
            nonlocal cond
            if course not in H:
                return 
            if course in state:
                cond = False
                return 
            state.add(course)
            for c in H[course]:
                DFS(c)
            # optimality move : if course is checked block it 
            H[course]=[]
            state.remove(course)
            

        for i in range(numCourses):
            cond=True
            DFS(i)
            if not cond:
                return False
        return True


        





        
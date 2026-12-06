class Solution:
    def canJump(self, nums: List[int]) -> bool:
        state = False
        memo = {}
        res = 1000
        def DFS(i):
            nonlocal res
            if i in memo:
                return memo[i]
            nonlocal state
            if i==len(nums)-1:
                state = True
                return state
            if i>len(nums)-1:
                return False
            if nums[i]==0:
                return False
            for k in range(i+1, min(len(nums), i+nums[i]+1)):
                res = DFS(k)
            memo[i]=res
            return res
        DFS(0)
        return state

        


        
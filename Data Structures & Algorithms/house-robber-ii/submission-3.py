class Solution:
    def rob(self, nums: List[int]) -> int:
        memo=[-1]*(len(nums))
        bebo=[-1]*(len(nums))
        def DP(i, Cycle, memo):
            if len(nums)>1 and i==len(nums)-1 and Cycle:
                return 0
            if i>=len(nums):
                return 0
            if memo[i]==-1:
                memo[i]= max(DP(i+1, Cycle, memo), nums[i]+DP(i+2, Cycle, memo)) 
            return memo[i]

        return max(DP(0, True, memo), DP(1, False, bebo))


        
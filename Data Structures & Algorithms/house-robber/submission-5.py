class Solution:
    def rob(self, nums: List[int]) -> int:

        cum_robs = [-1] * (len(nums)) + [0, 0]

        


        def dfs(nums, i):
            if not(nums):
                return 0
            
            if len(nums)==1:
                return nums[0]
            if i>=len(cum_robs)-2:
                return 0
            #we rob the first house
            if i+2<len(cum_robs)-2 and cum_robs[i+2] == -1:
                cum_robs[i+2] = dfs(nums[2:], i+2)

            r1 = nums[0] + cum_robs[i+2]
           
            if i+1 < len(cum_robs)-1 and cum_robs[i+1] == -1:
                cum_robs[i+1] = dfs(nums[1:], i+1)

            #we don't rob it
            r2 = cum_robs[i+1]

            return max(r1, r2)

        return dfs(nums, 0)
        
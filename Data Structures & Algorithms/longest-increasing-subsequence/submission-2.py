class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        '''
        recurrence relation:
        dp[4] = max(1,
                    1 + dp[1],
                    1 + dp[2],
                    1 + dp[3])
        '''
        dp = [1] * len(nums)
        for i in range(1, len(nums)):
            for j in range(0, i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], 1 + dp[j])
        
        return max(dp)




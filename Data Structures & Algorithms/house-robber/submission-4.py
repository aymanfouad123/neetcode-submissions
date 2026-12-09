class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        bottom up

        recurrence relation would be, 
        dp[x] = max(dp[x-1], nums[x]+dp[x-2])
        '''
        if len(nums) == 1:
            return nums[0]
            
        store = [0]*len(nums)
        store[0] = nums[0]
        store[1] = max(nums[0], nums[1])

        for x in range(2, len(nums)):
            store[x] = max(store[x-1], nums[x] + store[x-2])
        
        return store[-1]
            
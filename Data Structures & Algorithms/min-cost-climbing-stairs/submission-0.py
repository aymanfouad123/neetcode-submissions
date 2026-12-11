class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        '''
        prev our idea was dp[i] = number of ways to reach i
        now, dp[i] = min cost to reach i

        the goal is to reach the top, i.e, n+1 (not the last element in list, we need to jump one out)
        therefore, n = len(cost)
        
        bottom up approach:
        '''

        n = len(cost) 
        dp = [0]*(n+1)

        # we can start at index 0 or 1; therefore cost to get there is 0
        dp[0] = 0
        dp[1] = 0

        for i in range(2, n+1):
            dp[i] = min(dp[i-1]+cost[i-1], dp[i-2]+cost[i-2])
        
        return dp[n]


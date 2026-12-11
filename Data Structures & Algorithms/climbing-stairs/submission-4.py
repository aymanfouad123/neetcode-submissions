class Solution:
    def climbStairs(self, n: int) -> int:
        '''
        bottom up: to reach step i, 
        we either need to take one step from i-1 or two steps from i-2

        so ways to reach i is the sum of the ways to reach the prev 2 two steps. 
        '''
        if n <= 2:
            return n

        dp = [0]*(n+1)

        dp[1], dp[2] = 1, 2

        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[-1]
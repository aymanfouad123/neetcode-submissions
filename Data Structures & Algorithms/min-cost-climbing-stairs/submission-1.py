class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # top down
        memo = {}

        def dfs(i):
            if i <= 1:
                return 0

            if i in memo:
                return memo[i]

            memo[i] = min(cost[i-1]+dfs(i-1), cost[i-2]+dfs(i-2))

            return memo[i]
        
        return dfs(len(cost))
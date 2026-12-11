class Solution:
    def climbStairs(self, n: int) -> int:
        '''
        top down: 
        to get to n, we can only do that from either taking one jump from n-1
        or two jumps from n-2
        
        i.e, dfs(5) = dfs(4) + dfs(3)
        '''
        memo = {}

        def dfs(i):
            if i <= 2: return i
            if i in memo: return memo[i]

            memo[i] = dfs(i-1) + dfs(i-2)
            return memo[i]
        
        return dfs(n)

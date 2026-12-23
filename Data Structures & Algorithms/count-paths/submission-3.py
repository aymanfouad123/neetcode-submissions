class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        '''
        initial dp intuition is how many ways from mxn can we reach the end. 
        so, dp[r][c] = number of unique paths from (r, c)

        question states: 
        allowed to move either 
        1. down (r+1, c), or
        2. to the right (r, c+1)
        '''

        memo = {}

        def dfs(r, c):
            # success
            if r == m - 1 and c == n - 1: return 1
            
            # out of bounds
            if r == m or c == n: return 0

            if (r,c) in memo: return memo[(r,c)]

            memo[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)

            return memo[(r, c)]
        
        return dfs(0,0)

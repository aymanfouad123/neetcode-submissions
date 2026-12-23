class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # space efficient soln using curr row and prev row 
        below = [1] * n

        for r in range(m-1):
            current = [1] * n
            
            for c in range(n - 2, -1, -1):
                right = current[c + 1]
                down = below[c]
                
                current[c] = right + down

            below = current

        return below[0]
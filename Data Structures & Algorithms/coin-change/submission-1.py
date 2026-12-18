class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        '''
        dfs(amount) = minimum number of coins needed to make amount
        top down
        '''

        memo = {}

        def dfs(amount):
            if amount in memo: return memo[amount]

            if amount == 0: return 0

            if amount < 0: return float("inf")

            minimum = float("inf")

            for coin in coins:
                choice = 1 + dfs(amount - coin)
                minimum = min(minimum, choice)
            
            memo[amount] = minimum

            return memo[amount]

        result = dfs(amount)

        return -1 if result == float("inf") else result


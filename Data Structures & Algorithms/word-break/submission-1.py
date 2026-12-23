class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp bottom up
        n = len(s)
        dp = [False] * (n + 1)

        dp[0] = True

        for i in range(1, n+1):
            for word in wordDict:
                wlength = len(word)
                if i >= wlength and s[i-wlength:i] == word:
                    # before we mark dp[i] as true, 
                    # we need to check if prev substrings can be segmented
                    if dp[i-wlength]:
                        dp[i] = True
                        break 
        
        return dp[-1]
            
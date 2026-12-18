class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        result = nums[0]
        curMin, curMax = 1, 1

        for num in nums:
            candidates = (num, num*curMin, num*curMax)
            curMax = max(candidates)
            
            # carrying min val for potential neg ele
            curMin = min(candidates)    
            
            result = max(curMax, result)
        
        return result
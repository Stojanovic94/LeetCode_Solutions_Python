from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx1 = mx2 = 0
        
        for x in nums:
            val = abs(x)
            if val > mx1:
                mx2 = mx1
                mx1 = val
            elif val > mx2:
                mx2 = val
                
        return mx1 * mx2 * 10**5

from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        def sum_subarray_mins(arr: List[int]) -> int:
            stack = []
            total = 0
            # Append -inf as a sentinel to flush remaining elements at the end
            for i, num in enumerate(arr + [float('-inf')]):
                while stack and arr[stack[-1]] > num:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    # Count of subarrays where arr[mid] is the minimum
                    count = (mid - left) * (i - mid)
                    total += arr[mid] * count
                stack.append(i)
            return total

        # Negating the array turns finding maximums into finding minimums
        max_sum = -sum_subarray_mins([-x for x in nums])
        min_sum = sum_subarray_mins(nums)
        
        return max_sum - min_sum

from typing import List


class Solution:

  def longestSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
      return n

    # left[i]: length of longest non-decreasing subarray ending at index i
    left = [1] * n
    for i in range(1, n):
      if nums[i] >= nums[i - 1]:
        left[i] = left[i - 1] + 1

    # right[i]: length of longest non-decreasing subarray starting at index i
    right = [1] * n
    for i in range(n - 2, -1, -1):
      if nums[i] <= nums[i + 1]:
        right[i] = right[i + 1] + 1

    # Baseline answer: longest run without any replacement (or extending edges by 1)
    ans = max(max(left), 1 + right[1], left[n - 2] + 1)

    # Try replacing each interior element nums[i]
    for i in range(1, n - 1):
      if nums[i - 1] <= nums[i + 1]:
        # We can pick a value between nums[i-1] and nums[i+1] to bridge both runs
        ans = max(ans, left[i - 1] + 1 + right[i + 1])
      else:
        # Cannot bridge both sides; extend either the left run or the right run by 1
        ans = max(ans, left[i - 1] + 1, 1 + right[i + 1])

    return ans

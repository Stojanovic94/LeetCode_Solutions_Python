class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        size = len(nums)
        total = sum(nums)
        prefix = 0
        best_index = 0
        best_difference = float("inf")
        for index, value in enumerate(nums):
            prefix += value
            left = prefix // (index + 1)
            right_size = size - index - 1
            right = (total - prefix) // right_size if right_size else 0
            difference = abs(left - right)
            if difference < best_difference:
                best_index = index
                best_difference = difference
                if difference == 0:
                    break
        return best_index
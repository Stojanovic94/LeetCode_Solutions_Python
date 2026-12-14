from typing import List


class Solution:

  def countPyramids(self, grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])

    def count_upward(g: List[List[int]]) -> int:
      # dp[r][c] stores the max height of a pyramid with apex at (r, c)
      dp = [row[:] for row in g]
      total = 0

      # Iterate from the second-to-last row up to the top
      for r in range(m - 2, -1, -1):
        for c in range(1, n - 1):
          if dp[r][c] == 1:
            dp[r][c] = 1 + min(
                dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1]
            )
            # A pyramid of height h contributes (h - 1) valid pyramids
            total += dp[r][c] - 1
      return total

    # Count regular pyramids + inverse pyramids (by flipping the grid upside down)
    return count_upward(grid) + count_upward(grid[::-1])

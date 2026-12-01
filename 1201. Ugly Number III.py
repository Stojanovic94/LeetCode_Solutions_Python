import math


class Solution:

  def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    # Helper to compute Least Common Multiple
    def lcm(x, y):
      return (x * y) // math.gcd(x, y)

    ab = lcm(a, b)
    ac = lcm(a, c)
    bc = lcm(b, c)
    abc = lcm(ab, c)

    # Counts how many ugly numbers are <= num
    def count_ugly(num):
      return (
          (num // a)
          + (num // b)
          + (num // c)
          - (num // ab)
          - (num // ac)
          - (num // bc)
          + (num // abc)
      )

    left, right = 1, 2 * (10**9)

    while left < right:
      mid = left + (right - left) // 2
      if count_ugly(mid) < n:
        left = mid + 1
      else:
        right = mid

    return left

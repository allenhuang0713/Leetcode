  # 217. Contains Duplicate
  # https://leetcode.com/problems/contains-duplicate/
  #
  # 思路：用 set 記錄出現過的數字，遇到重複就回傳 True
  # 關鍵：需要快速查找 → 用 set（O(1)）而不是 list（O(n)）
  # Time: O(n) | Space: O(n)

  class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
      seen = set()
      for num in nums:
        if num in seen:
          return True
        seen.add(num)
      return False
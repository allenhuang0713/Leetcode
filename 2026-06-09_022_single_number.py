# 136. Single Number
# 陣列裡每個數出現兩次，只有一個出現一次，找出那個落單的數。
# 要求：O(n) 時間、O(1) 額外空間。
#
# 解法：XOR（位元互斥或）全部串起來
#   a ^ a = 0   （自己跟自己抵銷）
#   a ^ 0 = a   （跟 0 不變）
#   交換律/結合律成立 → 順序無所謂，成對的兩兩抵銷成 0，只剩落單的那個
from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for n in nums:
            res = n ^ res
        return res

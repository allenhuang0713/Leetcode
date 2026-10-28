# 268. Missing Number
# 陣列裝 [0..n] 共 n+1 個數裡的 n 個，找出漏掉的那一個。
# 要求：O(n) 時間、O(1) 額外空間。
#
# 解法：高斯求和差（理想總和 − 實際總和 = 漏掉的數）
#   res = n + Σ(i − nums[i])
#       = n + (0+1+…+(n−1)) − Σnums
#       = (0+1+…+n) − Σnums
#   起手放 len(nums)=n 先把「少的那一格」補進去，剛好湊齊完整總和 0+1+…+n；
#   再把索引 i 跟 nums[i] 逐項配對相減，邊加邊減不會溢位。
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = len(nums)
        for i in range(len(nums)):
            res += (i - nums[i])
        return res

    # 對照組（同屬位元家族，接 136 XOR）：把索引 0..n 跟元素值全部 XOR，
    # 成對抵銷只剩漏掉的數；O(n)/O(1)，且換成 C++/Java 也完全不怕溢位。
    def missingNumber_xor(self, nums: List[int]) -> int:
        res = len(nums)
        for i, num in enumerate(nums):
            res ^= i ^ num
        return res

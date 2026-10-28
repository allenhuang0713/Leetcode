# 66. Plus One
# 用陣列表示一個非負整數（每格一位、最高位在最前面），把它加 1 後回傳。
# 例：[1,2,3] -> [1,2,4]；[1,2,9] -> [1,3,0]；[9,9,9] -> [1,0,0,0]
#
# 解法：直式加法 / 里程表的「進位」
#   先 digits[::-1] 反轉，讓最低位在 index 0（切片是複製新 list，不會動到輸入）
#   one 當進位旗標 + while one：
#     是 9   -> 歸零，one 維持 1 繼續往上進
#     不是 9 -> +1，one = 0 結束
#   「全是 9」靠 i 越界 -> append(1) 補出最高位的進位
#   最後再 [::-1] 翻回正常順序
from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits = digits[::-1]       # 反轉，最低位移到 index 0（複製，不動輸入）
        one = 1                     # 要加的那個 1（進位旗標）
        i = 0
        while one:
            if i < len(digits):
                if digits[i] == 9:
                    digits[i] = 0   # 9 -> 歸零，one 維持 1 繼續進位
                else:
                    digits[i] += 1  # 消化掉進位
                    one = 0
            else:
                digits.append(1)    # 全是 9，最高位再進一格
                one = 0
            i += 1
        return digits[::-1]         # 翻回正常順序

    # 替代寫法（無優劣、同一進位邏輯）：從尾巴倒著跑，遇到 <9 就 +1 馬上 early return；
    #   是 9 就歸零繼續；迴圈跑完還沒 return = 全是 9 -> 回傳 [1] + digits
    def plusOne_tail(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits       # 後面原封不動
            digits[i] = 0
        return [1] + digits         # 全是 9

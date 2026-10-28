# 70. Climbing Stairs
#
# 題目：
# 樓梯有 n 階，每次可以爬 1 階或 2 階。
# 問爬到第 n 階總共有幾種不同的爬法。
# 注意：n 是「題目給的輸入」（樓梯幾階），答案是「幾種爬法」。
#
# 核心觀察：這題就是費氏數列
# 要爬到第 n 階，最後一步只有兩種可能：
#   - 從第 n-1 階跨 1 階上來
#   - 從第 n-2 階跨 2 階上來
# 所以：f(n) = f(n-1) + f(n-2)
# 「能跨 1 階或 2 階」這件事，就藏在這個加號裡，不是靠迴圈次數表現的。
#
# 滾動變數技巧：
# 算 f(n) 只需要前兩個值，不必開整個陣列存全部歷史。
# 所以只用 prev、curr 兩個變數一路往上推 → 空間 O(1)。
#
# 迴圈為什麼跑 n-1 次：
# 迴圈開始前 curr 已經代表「第 1 階的答案」（樓梯已站在第 1 階）。
# 要從第 1 階推到第 n 階，中間隔 n-1 步（端點數 - 1 = 間隔數）。
# 迴圈在做的是「電腦一階一階填答案」，不是人在爬樓梯，別混淆。
#
# 驗證 n = 4：
#   開始   prev=1 curr=1   (curr 代表第1階)
#   第1次  prev=1 curr=2   (第2階)
#   第2次  prev=2 curr=3   (第3階)
#   第3次  prev=3 curr=5   (第4階) → 回傳 5
#   實際爬法：1111 / 112 / 121 / 211 / 22 = 5 種，正確
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:
    def climbStairs(self, n: int) -> int:
        prev, curr = 1, 1

        for _ in range(n - 1):
            prev, curr = curr, prev + curr

        return curr

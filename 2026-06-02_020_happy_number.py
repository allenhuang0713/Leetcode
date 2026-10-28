# 202. Happy Number
# 反覆把數字的「各位數字平方和」當成新的數字，最後變成 1 就是 happy number。
# 例：19 -> 1²+9²=82 -> 8²+2²=68 -> 6²+8²=100 -> 1²+0²+0²=1 -> True
# 卡進無限循環（永遠到不了 1）就不是 -> False。
#
# 解法：用 set 記錄看過的數
#   while n not in visit：重複出現代表卡進循環 -> return False
#   途中變 1 -> return True
#   拆位數模板：digit = n % 10 取個位、n = n // 10 砍掉個位，迴圈到 n 變 0
#   把平方和抽成 helper（sumOfSquares）讓主迴圈乾淨
#
# 進階（之後可挑戰）：快慢指標（Floyd cycle detection）做到 O(1) 空間、免 set


class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        while n not in visit:
            visit.add(n)
            n = self.sumOfSquares(n)
            if n == 1:
                return True
        return False

    def sumOfSquares(self, n: int) -> int:
        output = 0
        while n:
            digit = n % 10      # 取個位
            output += digit ** 2
            n = n // 10         # 砍掉個位
        return output

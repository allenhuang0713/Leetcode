# 191. Number of 1 Bits（Hamming Weight 漢明權重）
# 給一個整數，回傳它二進位表示中有幾個 1。
# 要求：時間最好跟「1 的個數」成正比，而不是跟總位元數成正比。
#
# 解法：Brian Kernighan 演算法 —— n = n & (n - 1) 每次清掉「最低位的那個 1」
#   關鍵性質：n - 1 會把最低位的 1 翻成 0、並把它右邊的 0 全變成 1
#       例 n    = 1011 0000
#          n-1  = 1010 1111
#          n&(n-1) = 1010 0000  ← 最低位的 1 被消掉了
#   所以迴圈跑幾次 = 有幾個 1，比逐位 >>1 檢查（要跑滿 32 位）更快


class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            n = n & (n - 1)   # 每次抹掉一個最低位的 1
            res += 1
        return res

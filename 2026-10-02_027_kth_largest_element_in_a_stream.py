# 703. Kth Largest Element in a Stream
#
# 思路：
# 想像頒獎台只有 k 個位子，答案永遠是「台上最後一名」。
#
# 1. 台下的分數不用留：
#    分數只會增加、不會刪除，被擠下台的分數永遠回不來。
#    所以 heap 只留前 k 大的 k 個數。
#
# 2. 用 min heap（不用轉負數）：
#    最常要看的是「台上最小的那個」：
#    - 它就是要回傳的第 k 大
#    - 新分數也是跟它比，決定能不能上台
#    Python 的 heapq 本來就是 min heap，heap[0] 就是最小值。
#    （對照 1046 Last Stone Weight 要最大值，才需要轉負數。）
#
# __init__：
#   heapify 之後，人數超過 k 就一直 pop 掉最小的。
#   nums 比 k 少也沒關係，while 不跑；題目保證回傳時人數一定 >= k。
#
# add：
#   先 push 上台，超過 k 人就 pop 最小的，再回傳 heap[0]。
#   不用先判斷「夠不夠格上台」：不夠格的新分數 push 進去後自己就是最小，
#   馬上被 pop 掉。每次只加一個人，所以用 if 不用 while。
#
# 例：k = 3, nums = [4, 5, 8, 2] → 初始化後台上剩 [4, 5, 8]
#   add(3)  → push 後 3,4,5,8 → pop 3  → 回傳 4
#   add(5)  → push 後 4,5,5,8 → pop 4  → 回傳 5
#   add(10) → push 後 5,5,8,10 → pop 5 → 回傳 5
#   add(9)  → push 後 5,8,9,10 → pop 5 → 回傳 8
#   add(4)  → push 後 4,8,9,10 → pop 4 → 回傳 8
#
# 注意：
# self.heap = nums 沒有複製，會直接改到傳進來的 list。
# 這題無所謂；若不想動到輸入，可寫 self.heap = nums[:]（像 66 Plus One 的 [::-1]）。
#
# Time Complexity: __init__ O(n log n)、add O(log k)
# Space Complexity: O(k)

import heapq
from typing import List


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

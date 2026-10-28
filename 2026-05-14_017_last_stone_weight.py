# 1046. Last Stone Weight
#
# 思路：
# 題目每一輪都要拿出「目前最重的兩顆石頭」。
# 這種需要一直取最大值的情境，適合用 heap。
#
# Python 的 heapq 是 min heap：
# - heappop 會拿出最小值
# - 題目要最大值
#
# 所以把每顆石頭重量都轉成負數：
# - 原本最大重量 8 變成 -8
# - -8 在 heap 裡是最小值
# - 因此 heappop 會先拿到原本最重的石頭
#
# 每輪：
# 1. pop 出 first 和 second
# 2. 如果兩顆重量相同，兩顆都消失
# 3. 如果不同，把剩下的重量放回 heap
#
# 注意：
# first 和 second 都是負數。
# 例如原本是 8 和 7：
# - first = -8
# - second = -7
# - 剩下重量是 1，但 heap 裡要放 -1
# - first - second = -8 - (-7) = -1
#
# Time Complexity: O(n log n)
# Space Complexity: O(n)

import heapq
from typing import List


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)

            if first != second:
                heapq.heappush(stones, first - second)

        return -stones[0] if stones else 0

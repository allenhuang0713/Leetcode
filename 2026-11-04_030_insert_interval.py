# 57. Insert Interval（NeetCode：Insert New Interval）— 第二題 Medium
#
# 題目：intervals 已照 start 排好、彼此不重疊；插入 newInterval，有疊到就合併。
#
# 解法一（偷懶版，O(n log n)）：把 newInterval 放進去 → 排序 → 跑一次 56 Merge Intervals。
#   先把第一段放進 res。之後每一段，拿「res 最後一段的 end」比「這一段的 start」：
#   - 疊到（>=）→ res 最後一段的 end 改成「兩個 end 取較大」
#   - 沒疊到   → append 這一段
#
# 解法二（下面的寫法，O(n)）：intervals 已經排好序，不用再排，一次掃過去分三段：
#   1. 完全在新區間左邊：這段的 end < 新區間的 start → 原封不動放進 res
#   2. 跟新區間疊到：這段的 start <= 新區間的 end → 併進新區間
#      （start 取較小、end 取較大），全部併完才把新區間放進 res
#   3. 剩下的都在右邊 → 原封不動放進 res
#
# 例：intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]]，newInterval = [4,8]
#   第 1 段：[1,2] end 2 < 4 → 放進去；[3,5] end 5 不 < 4 → 換第 2 段
#   第 2 段：[3,5]  3 <= 8  → 新區間 [3,8]
#            [6,7]  6 <= 8  → [3,8]
#            [8,10] 8 <= 8  → [3,10]
#            [12,16] 12 > 10 → 停，放進 [3,10]
#   第 3 段：[12,16] 放進去
#   答案 [[1,2],[3,10],[12,16]]
#
# 我踩到的坑（2026-11-04，JS 寫）：
# - [...intervals, ...newInterval]：newInterval 本身就是一段，不要展開。
#   展開會變成 [[1,3],[6,9], 2, 5]；正確是 [...intervals, newInterval]。
# - sort 又寫成回傳布林值 a[0] < b[0]、箭頭函式後面接 return 又沒加大括號：
#   正確是 .sort((a, b) => a[0] - b[0])（第三週同一個坑）。
# - 在迴圈裡 return 想處理最後一圈：return 會結束整個函式；
#   迴圈跑完之後在外面 return res 就好。
# - for (i = 0; ...) 少了 let ⇒ i 變成全域變數。
# - 疊到時第一個反應是「改成這段的 end」：遇到 [1,10] 接 [2,3] 會變成 [1,3]，
#   被包住的情況會縮短 ⇒ 兩個 end 取較大（56 的筆記寫過同一條）。
# + 這次 end 比 start 一次就講對，前兩週 [0]／[1] 比錯欄位的坑沒再犯。
#
# Time Complexity: O(n)（掃一遍；偷懶版因為排序是 O(n log n)）
# Space Complexity: O(n)（res）

from typing import List


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        i, n = 0, len(intervals)

        while i < n and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        res.append(newInterval)

        while i < n:
            res.append(intervals[i])
            i += 1

        return res

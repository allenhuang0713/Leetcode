# 56. Merge Intervals（NeetCode：Merge Intervals）— 第一題 Medium
#
# 思路：
# 1. 先照開始時間排序（同 252 Meeting Rooms）：
#    排好之後，會疊到的一定是「相鄰」的，只要跟 res 最後一段比。
#
# 2. 每一段只走一條路：
#    - 這段的 start <= res 最後一段的 end ⇒ 疊到 ⇒ 把最後一段的 end 改成兩個 end 的較大值
#    - 沒疊到 ⇒ append 成新的一段
#    用 >= 不用 >：[1,4] 和 [4,5] 端點相接也要合併成 [1,5]（跟 252 相反）。
#    end 取 max：[1,10] 和 [2,3] 是「整段被包住」，直接拿後一段的 end 會變成 [1,3]。
#    start 不用改：排序過，res 最後一段的 start 一定比較小。
#
# 例：[[1,4],[0,2],[3,5],[7,8],[6,7]] 排序後 [[0,2],[1,4],[3,5],[6,7],[7,8]]
#   [1,4]：1 <= 2 → [0,4]
#   [3,5]：3 <= 4 → [0,5]
#   [6,7]：6 > 5  → append
#   [7,8]：7 <= 7 → [6,8]
#   答案 [[0,5],[6,8]]
#
# 我踩到的坑（2026-10-28）：
# - 又比成 start 比 start（b[-1][0] > a[i][0]）：跟 252 第一版同一個坑。
#   排序後 start 只會遞增，這行永遠不成立 ⇒ 永遠不合併。
#   說得出「start <= 最後一段的 end」，翻成程式時 [0]／[1] 對錯欄位。
# - 迴圈裡寫 return 想「跳下一圈」：return 是結束整個函式，跳下一圈是 continue。
# - for (i = 0; i <= a.length; i++) 多跑一圈：長度 5 的 index 是 0～4，要用 <。
# - if(!i) 跟後面的 if/else 是兩組分開的判斷，i=0 兩組都會走。
#   改法：第一段在迴圈外先放進 res，迴圈從 1 開始。
# - JS／Python 混寫，每一版都改這裡壞那裡：append、b[-1]、min/max 是 Python；
#   JS 要 push、b[b.length-1]（或 b.at(-1)）、Math.max；
#   JS sort 比較函式要回傳數字（a[0] - b[0]），回傳布林值排序不可靠。
#
# 備註：下面 res 已經先放了 intervals[0]，迴圈卻從 0 開始 ⇒ i=0 會跟自己合併一次。
# 不會錯（max 合出來還是原本那段），但多跑一圈；改成 range(1, len(intervals)) 較乾淨。
#
# 對照 NeetCode 寫法：for start, end in intervals[1:]:（拆包，= JS 的 for (const [start, end] of ...)）
# 不用一直寫 intervals[i][0]、intervals[i][1]。
#
# Time Complexity: O(n log n)（排序；掃一遍只要 O(n)）
# Space Complexity: O(n)（res）

from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = [intervals[0]]
        for i in range(len(intervals)):
            if res[-1][1] >= intervals[i][0]:
                res[-1][1] = max(res[-1][1], intervals[i][1])
            else:
                res.append(intervals[i])
        return res

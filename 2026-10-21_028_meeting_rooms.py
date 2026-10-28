# 252. Meeting Rooms（NeetCode：Meeting Schedule）
#
# 思路：
# 一個人能參加全部會議 ⇔ 沒有任兩場時間重疊。
#
# 1. 先照開始時間排序：
#    亂序時要每一場跟其他所有場比（O(n²)）；
#    排好之後，會撞的一定是「相鄰」的兩場，只要比前後。
#
# 2. 比「前一場的 end」和「後一場的 start」：
#    前一場還沒結束、後一場就開始了 ⇒ 撞。
#    用 > 不用 >=：8 點結束、8 點開始不算撞。
#
# 例：[(0,30), (5,10), (15,20)] 排序後不變
#   i=1：前一場 end 30 > 這場 start 5 → 撞，回傳 False
#
# 我踩到的坑（2026-10-21）：
# - 第一版比成 a[i].start > a[i+1].start：排序後 start 一定遞增，
#   這行永遠不成立 ⇒ 永遠回傳 True。說得出思路，寫的時候比錯欄位。
# - list.sort() 是「原地排序、回傳 None」：a = intervals.sort(...) 會得到 None。
#   要嘛 intervals.sort(key=...) 之後直接用 intervals，
#   要嘛 a = sorted(intervals, key=...)（回傳新 list）。
# - key=lambda x: x.start：lambda ＝ JS 的 (x) => x.start（沒名字的一行函式）；
#   key ＝「每個元素拿什麼來比」，sort 先對每個元素呼叫一次、再用回傳值排。
#   JS 是給「兩兩比較」的函式，Python 是給「取值」的函式；要倒序加 reverse=True。
#   ❌ key=x.start：key 要「函式」，x.start 是「現在就取值」，x 沒定義 ⇒ NameError。
#   x 是 lambda 的參數，不是自己宣告一次的變數：sort 對每個元素呼叫一次，
#   那一次的 x 就是那個元素（像 JS intervals.map(x => x.start) 的 x）。
# - JS 的 sort 比較函式要回傳數字（s.start - d.start），回傳布林值排序不可靠。
# - 從 i=1 開始比 i-1 和 i，就不用另外擋 a[i+1] 超出範圍。
# - 0 場或 1 場會議：迴圈不跑，直接回傳 True。
#
# Time Complexity: O(n log n)（排序；掃一遍只要 O(n)）
# Space Complexity: O(1) 額外空間（不算排序本身；Python 的 Timsort 最壞要 O(n)）

from typing import List


class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        for i in range(1, len(intervals)):
            if intervals[i - 1].end > intervals[i].start:
                return False
        return True

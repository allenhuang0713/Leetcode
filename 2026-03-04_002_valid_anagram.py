# 242. Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
#
# Given two strings s and t, return true if t is an anagram of s.
# An anagram uses all the original letters exactly once.
#
# Example 1: s = "anagram", t = "nagaram" -> True
# Example 2: s = "rat", t = "car" -> False
#
# Time: O(n) | Space: O(1) — at most 26 lowercase letters

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        return countS == countT

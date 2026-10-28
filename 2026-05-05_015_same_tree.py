# 100. Same Tree
#
# 思路：
# 比較兩棵樹是否完全一樣：
# 1. 兩個節點都不存在，代表這個位置一樣，回傳 True
# 2. 只有一個節點不存在，代表結構不同，回傳 False
# 3. 兩個節點都存在，但值不同，回傳 False
# 4. 目前節點相同，繼續比較左子樹和右子樹
#
# Time Complexity: O(n)
# Space Complexity: O(h)


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

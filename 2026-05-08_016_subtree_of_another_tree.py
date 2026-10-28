# 572. Subtree of Another Tree
#
# 思路：
# 這題可以拆成兩層遞迴：
# 1. isSubtree(root, subRoot)
#    - 判斷 subRoot 是否出現在 root 的某個節點底下
#    - 每走到 root 的一個節點，就用 sameTree 檢查一次
#    - 如果目前節點不是，就繼續往 root.left 和 root.right 找
#
# 2. sameTree(s, t)
#    - 判斷兩棵樹是否完全一樣
#    - 兩個節點都不存在，代表這個位置相同
#    - 只有一個節點不存在，代表結構不同
#    - 兩個節點值不同，代表不是同一棵樹
#    - 目前節點相同時，繼續比較左子樹和右子樹
#
# Time Complexity: O(m * n)
# - m 是 root 的節點數
# - n 是 subRoot 的節點數
# - 最壞情況下，root 每個節點都要拿來跟 subRoot 比一次
#
# Space Complexity: O(h)
# - h 是遞迴深度，最壞情況可能是 O(m + n)


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True

        if not root:
            return False

        if self.sameTree(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def sameTree(self, s, t):
        if not s and not t:
            return True

        if not s or not t or s.val != t.val:
            return False

        return self.sameTree(s.left, t.left) and self.sameTree(s.right, t.right)

class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def double(node: Optional[ListNode]) -> int:
            if not node:
                return 0
            val = 2 * node.val + double(node.next)
            node.val = val % 10
            return val // 10

        res = double(head)
        return head if not res else ListNode(res, head)

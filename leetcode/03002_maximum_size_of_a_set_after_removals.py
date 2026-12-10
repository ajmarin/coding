class Solution:
    def maximumSetSize(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        s1, s2 = set(nums1), set(nums2)
        both = s1 & s2
        p1 = min(len(s1) - len(both), n // 2)
        p2 = min(len(s2) - len(both), n // 2)
        return min(p1 + p2 + len(both), n)

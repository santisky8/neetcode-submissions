class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        total = len(a) + len(b)
        half = total // 2
        lo, hi = 0, len(a)
        while True:
            i = (lo + hi) // 2
            j = half - i
            aleft = a[i - 1] if i > 0 else float("-inf")
            aright = a[i] if i < len(a) else float("inf")
            bleft = b[j - 1] if j > 0 else float("-inf")
            bright = b[j] if j < len(b) else float("inf")
            if aleft <= bright and bleft <= aright:
                if total % 2:
                    return float(min(aright, bright))
                return (max(aleft, bleft) + min(aright, bright)) / 2
            elif aleft > bright:
                hi = i - 1
            else:
                lo = i + 1

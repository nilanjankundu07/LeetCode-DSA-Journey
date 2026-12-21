
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:

        # Always binary search the smaller array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        left = 0
        right = m

        half = (m + n + 1) // 2

        while left <= right:
            i = (left + right) // 2
            j = half - i

            left1 = float("-inf") if i == 0 else nums1[i - 1]
            right1 = float("inf") if i == m else nums1[i]

            left2 = float("-inf") if j == 0 else nums2[j - 1]
            right2 = float("inf") if j == n else nums2[j]

            # Check whether the partition is correct
            if left1 <= right2 and left2 <= right1:

                # Total number of elements is odd
                if (m + n) % 2 == 1:
                    return float(max(left1, left2))

                # Total number of elements is even
                return (max(left1, left2) + min(right1, right2)) / 2

            # Move binary search towards the left
            elif left1 > right2:
                right = i - 1

            # Move binary search towards the right
            else:
                left = i + 1

        return 0.0

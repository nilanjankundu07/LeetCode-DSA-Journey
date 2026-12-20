
# ==========================================
# Problem: Two Sum
# LeetCode: 1
# Difficulty: Easy
# Topic: Array, Hash Table
# Approach: HashMap (Dictionary)
# Time Complexity: O(n)
# Space Complexity: O(n)
# ==========================================

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

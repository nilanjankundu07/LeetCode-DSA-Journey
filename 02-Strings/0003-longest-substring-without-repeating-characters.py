
# ==========================================
# Problem: Longest Substring Without Repeating Characters
# LeetCode: 3
# Difficulty: Medium
# Topic: String, Hash Map, Sliding Window
# Approach: Sliding Window + Dictionary
# Time Complexity: O(n)
# Space Complexity: O(min(n, k))
# ==========================================

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        seen = {}
        left = 0
        max_length = 0

        for right in range(len(s)):

            if s[right] in seen and seen[s[right]] >= left:
                left = seen[s[right]] + 1

            seen[s[right]] = right

            current_length = right - left + 1

            max_length = max(max_length, current_length)

        return max_length

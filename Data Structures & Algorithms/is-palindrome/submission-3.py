class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(c.lower() for c in s if c.isalnum())

        left = ""
        right = ""

        for i in range(len(cleaned) // 2):
            left += cleaned[i]
            right += cleaned[len(cleaned) - 1 - i]

        return left == right
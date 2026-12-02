class Solution:
    def balancedString(self, s: str) -> int:
        
        left = 0

        minLength = float("inf")

        charCount = {}

        for ch in s:
            if ch in charCount:
                charCount[ch] += 1
            else:
                charCount[ch] = 1

        requiredCount = len(s) // 4
        
        if max(charCount.values()) == requiredCount:
            return 0

        for right in range(len(s)):

            charCount[s[right]] -= 1

            while max(charCount.values()) <= requiredCount:

                minLength = min(minLength, (right-left)+1)

                charCount[s[left]] += 1

                left +=1

        return minLength
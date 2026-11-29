class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        maxLength = 0
        charCount = {}
        
        for right in range(len(s)):

            if s[right] in charCount:
                charCount[s[right]] += 1
            else:
                charCount[s[right]] = 1

            windowLength = (right - left) + 1

            while windowLength - max(charCount.values()) > k:

                charCount[s[left]] -= 1

                if charCount[s[left]] == 0:
                    charCount.pop(s[left])
                
                left += 1

                windowLength = (right-left) + 1
            
            maxLength = max(maxLength, windowLength)
        
        return maxLength

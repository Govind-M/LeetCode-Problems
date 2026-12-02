class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        
        left = 0

        countDict = {}

        maxLength = 0


        for right in range(len(s)):

            if s[right] in countDict:
                countDict[s[right]] += 1
            else:
                countDict[s[right]] = 1

            
            while max(countDict.values()) > 2:

                countDict[s[left]] -= 1

                left +=1

            maxLength = max(maxLength, (right-left)+1)

        return maxLength
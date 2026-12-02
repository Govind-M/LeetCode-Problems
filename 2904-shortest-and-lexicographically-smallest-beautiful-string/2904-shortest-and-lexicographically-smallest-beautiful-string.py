class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        left = 0

        shortLength = float("inf")

        currLength = 0

        currOneCount = 0

        currStr = ""

        shortest = ""

        for right in range(len(s)):
            if s[right] == "1":
                currOneCount += 1

            while currOneCount == k:
                
                currLength = (right-left) + 1

                currStr = s[left:right+1]

                if currLength < shortLength:
                    shortLength = currLength
                    shortest = currStr

                elif currLength == shortLength:

                    if currStr < shortest:

                        shortest = currStr

                if s[left] == "1":
                    currOneCount -= 1

                left += 1

        
        return shortest 

            
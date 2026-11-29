class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
        left = 0
        minCount = float("inf")
        currCount = 0

        for right in range(len(blocks)):

            if blocks[right] == "W":
                currCount += 1

            if (right-left) + 1 > k:
                if blocks[left] == "W":
                    currCount -= 1
                left += 1
            
            if (right-left) + 1 == k:
                minCount = min(minCount, currCount)

                if minCount == 0:
                    return 0

        return minCount


            

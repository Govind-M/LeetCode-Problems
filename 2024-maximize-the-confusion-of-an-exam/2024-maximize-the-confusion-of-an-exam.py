class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        
        left = 0
        tCount = 0
        fCount = 0
        maxCons = 0

        for right in range(len(answerKey)):

            if answerKey[right] == 'T':
                tCount += 1
            else:
                fCount += 1

            while min(tCount,fCount) > k:

                if answerKey[left] == 'T':
                    tCount -= 1
                else:
                    fCount -= 1

                left += 1
            
            maxCons = max(maxCons, (right-left) + 1)

        return maxCons
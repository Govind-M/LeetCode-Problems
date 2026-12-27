class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        
        dp = {}

        n = len(questions)

        def fn(i):

            if i >= n:
                return 0
            
            if i in dp:
                return dp[i]

            point = questions[i][0]
            brainpower = questions[i][1]

            solve = point + fn(i + brainpower + 1)
            skip = fn(i+1)

            dp[i] = max(solve,skip)

            return dp[i]
        
        return fn(0)


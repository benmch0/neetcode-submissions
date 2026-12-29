class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        total = 0
        for i in operations:
            if i == '+':
                score.append(int(score[-1]) + int(score[-2]))
            elif i == 'C':
                score.pop()
            elif i == 'D':
                score.append(int(score[-1])*2)
            else:
                score.append(int(i))
        return sum(score)

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        sum = 0
        for i in operations:
            if i == '+':
                score.append(score[-1] + score[-2])
                sum += score[-1]
            elif i == 'C':
                sum -= score.pop()
            elif i == 'D':
                score.append(score[-1]*2)
                sum += score[-1]
            else:
                score.append(int(i))
                sum += int(i)
        return sum

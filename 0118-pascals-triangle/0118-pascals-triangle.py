class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans = []

        for i in range(numRows):
            row = [1] * (i + 1)
            prev = ans[i - 1] if i > 0 else None

            for j in range(1, i):
                row[j] = prev[j - 1] + prev[j]

            ans.append(row)
        
        return ans
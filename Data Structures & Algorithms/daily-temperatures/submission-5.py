class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        
        stack = []
        n = len(temps)
        res = [0]*n

        for r in range(n):
            while stack and temps[r] > stack[-1][0]:
                temp,l = stack.pop()
                res[l] = r-l
            stack.append((temps[r],r))
        return(res)
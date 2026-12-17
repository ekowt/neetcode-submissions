class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temps)
        l =0

        for r in range(len(temps)):
            while stack and temps[r] > stack[-1][0]:
                temp,index = stack.pop()
                res[index] = r-index
                
            
            stack.append((temps[r],r))
        
        return(res)
        

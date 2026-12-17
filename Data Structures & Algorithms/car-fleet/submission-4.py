class Solution:
    def carFleet(self, target: int, pos: List[int], speed: List[int]) -> int:
        
        stack = []
        n = len(speed)
        fleet = 0
        total = 0
        for i in range(n):
            stack.append((pos[i],speed[i]))
        stack.sort(reverse=True)
        
        for pos,speed in stack:
            time = (target-pos)/speed
            if time > total:
                total = time
                fleet+=1
        
        return(fleet)

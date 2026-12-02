class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(speed)
        fleet = 0
        val =-1
        stack = []

        for i in range(n):
            stack.append((position[i],speed[i]))
        stack.sort(reverse=True)
      
      
        for pos,speed in stack:
            time = (target-pos)/speed
            if time > val :
                fleet+=1
                val = time
        return(fleet)








       
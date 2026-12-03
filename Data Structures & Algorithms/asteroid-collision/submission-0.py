class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for i in asteroids :
            if i >0 :
                stack.append(i)
            elif i <0:
                alive = True 
                while stack and alive and stack[-1]>0:
                    val = abs(i)
                    if val == stack[-1]:
                        stack.pop()
                        alive = False 
                        break 
                    elif val >stack[-1]:
                        stack.pop()
                    else :
                        alive = False 
                        break
                if alive == True :
                    stack.append(i)
        return stack

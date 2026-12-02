class Solution:
    def isValid(self, s: str) -> bool:
        s_map = {"]":"[",")":"(","}":"{"} # map closing brackets to opening brackets
        stack = []
        for x in s: 
            if x in s_map : 
                if stack and stack[-1] == s_map[x] :   # (())]
                    stack.pop()
                else: 
                  return False
            else: 
              stack.append(x)
        if len(stack) == 0 : 
            return True
        return False
        
        
class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack  = []
        indexStack = []
        for i,ch in enumerate(s):
            if ch == '(':
                indexStack.append(len(stack))
            elif ch == ')':
                # write logic to reverse enclosing string
                left = indexStack[-1]
                right = len(stack)-1
                while left<=right:
                    stack[right], stack[left] = stack[left], stack[right]
                    left+=1
                    right-=1
                indexStack.pop()
            else:
                stack.append(ch)
        return "".join(stack)

print(Solution().reverseParentheses("(abcd)"))
print(Solution().reverseParentheses("(u(love)i)"))
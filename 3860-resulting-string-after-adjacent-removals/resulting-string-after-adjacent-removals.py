class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in s:
            if stack and (
                abs(ord(stack[-1]) - ord(i)) == 1 or abs(ord(stack[-1]) - ord(i)) == 25):
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)
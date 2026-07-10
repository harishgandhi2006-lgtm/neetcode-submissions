class Solution:
    def isValid(self, s: str) -> bool:
        close_to_open = {")":"(", "]" :"[", "}": "{"}
        stack = []
        for chars in s:
            if chars not in close_to_open:
                stack.append(chars)
            else:
                if not stack:
                    return False
                elif stack[-1] == close_to_open[chars]:
                    stack.pop(-1)
                else:
                    return False

        if not stack:
            return True
        else:
            return False
            

            

                
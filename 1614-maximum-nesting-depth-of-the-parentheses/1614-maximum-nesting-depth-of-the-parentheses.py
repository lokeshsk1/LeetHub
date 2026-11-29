class Solution:
    def maxDepth(self, s: str) -> int:
        
        st = []
        res = 0

        for i in s:

            if i == '(':
                st.append(i)
                res = max(res, len(st))
            elif i == ')':
                st.pop()
        
        return res
            
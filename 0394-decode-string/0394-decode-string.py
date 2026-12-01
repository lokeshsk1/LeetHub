class Solution:
    def decodeString(self, s: str) -> str:
        

        num = 0
        st = []
        res = []

        for i in s:

            if i.isdigit():
                num = (num*10) + int(i)
            elif i == ']':
                prev_res, prev_num = st.pop()
                res = prev_res + (res * prev_num)
            elif i == '[':
                st.append((res, num))
                res = []
                num = 0

            else:
                res.append(i)
        
        return ''.join(res)
                
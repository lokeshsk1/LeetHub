class Solution:
    def calculate(self, s: str) -> int:

        s = s.replace(' ', '')

        st = []
        
        i = 0
        num = 0

        if s[i] != '-':
            s = '+' + s

        while i < len(s):
            
            curr = s[i]
            i += 1

            while i < len(s) and s[i] not in '+-*/':
                num = (num*10) + int(s[i])
                i += 1
            
            if curr == '-':
                push = -num
            elif curr == '+':
                push = num
            elif curr == '*':
                push = st.pop() * num
            elif curr == '/':
                top = st.pop()
                if top < 0:
                    push = -(-top // num)
                else:
                    push = top // num

            st.append(push)
            num = 0

        # print(st)
        return sum(st)

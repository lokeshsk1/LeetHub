class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        
        st = []
        remove = []

        for i in range(len(s)):
            if s[i] == '(':
                st.append(i)
            elif s[i] == ')':
                if st:
                    st.pop()
                else:
                    remove.append(i)
        

        l = list(s)
        for i in remove + st:
            l[i] = ''

        return ''.join(l)

class Solution:
    def simplifyPath(self, path: str) -> str:
        

        l = path.split('/')
        # print(l)

        st = []

        for i in l:

            if i == '.':
                pass
            elif i == '..':
                if st:
                    st.pop()
            elif i != '':
                st.append(i)

        return "/" + "/".join(st)
        
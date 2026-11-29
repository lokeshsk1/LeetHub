class Solution:
    def simplifyPath(self, path: str) -> str:
        
        l = path.split('/')

        st = []

        for i in l:

            if i == '..':
                if st:
                    st.pop()
            elif i != '' and i != '.':
                st.append(i)

        return "/" + "/".join(st)
        
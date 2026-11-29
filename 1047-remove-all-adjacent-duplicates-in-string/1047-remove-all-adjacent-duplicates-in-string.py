class Solution:
    def removeDuplicates(self, s: str) -> str:
        

        st = ""
        s += ' '

        for i in s:
            if len(st) >= 2 and st[-1] == st[-2]:
                st = st[:-2]
            
            st += i
        
        return st[:-1]
            

class Solution:
    def reverseWords(self, s: str) -> str:
        
        s = s.strip()
        res = ""

        i = 0
        j = 0

        while j < len(s):
            
            while j < len(s) and s[j] != " ":
                j += 1
            
            j += 1
            print(s[i:j])
            res += s[i:j-1][::-1] + " "

            while j < len(s) and s[j] == " ":
                j += 1

            i = j
        
        print(res)
        return res[::-1][1:]

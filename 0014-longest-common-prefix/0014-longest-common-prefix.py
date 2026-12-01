class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        if len(strs) == 1:
            return strs[0]
            
        a = min(strs)
        b = max(strs)

        for i in range(len(a)):
            if a[i] != b[i]:
                return a[:i]
        
        return a
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        last_seen = dict()
        left = 0
        res = 0

        for right, e in enumerate(s):

            if e in last_seen:
                left = max(left, last_seen[e]+1)
            
            res = max(res, right-left+1)

            last_seen[e] = right

        return res
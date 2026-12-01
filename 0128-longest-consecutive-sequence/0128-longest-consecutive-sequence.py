class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        st  = set(nums)
        res = 0

        for i in st:
            if i-1 not in st:
                curr = i + 1
                while curr in st:
                    curr += 1
                    # st.remove(curr)
                
                res = max(res, curr-i)
        
        return res

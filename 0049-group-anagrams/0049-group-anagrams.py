class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hmap = defaultdict(list)

        for i in strs:
            si = "".join(sorted(i))
            hmap[si].append(i)
        
        # print(hmap)
        
        res = []
        for v in hmap.values():
            res.append(v)

        return res
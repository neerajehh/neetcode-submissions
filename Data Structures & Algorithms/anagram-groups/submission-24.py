class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_map = {}
        for s in strs: 
            key = ''.join(sorted(s))
            if key not in strs_map: 
                strs_map[key] = []
            strs_map[key].append(s)
        return list (strs_map.values())
        
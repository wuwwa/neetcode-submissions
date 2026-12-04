from collections import Counter
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        for s in strs:
            count = sorted(Counter(s).items())
            key = tuple(count)
            res[key].append(s)
        
        return list(res.values())
class Solution:
    # Suboptimal (encode:store len of each str, followed by special separator, append all strings together; decode:read lens to know how many chars to extract for original string)
    # TC: O(m + n); for each encode()/decode() fun. call
    # SC: O(m + n); for each encode()/decode() fun. call
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        sizes, res = [], []
        for s in strs:
            sizes.append(len(s))
        for sz in sizes:
            res.append(str(sz))
            res.append(',')
        res.append("#")
        res.extend(strs)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        sizes, res, i = [], [], 0
        
        while s[i] != '#':
            j = i 
            while s[j] != ',':
                j += 1
            sizes.append(int(s[i:j]))
            i = j + 1
        i += 1
        for sz in sizes:
            res.append(s[i:i + sz])
            i += sz
        return res














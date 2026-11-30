class Solution:
    # Optimal (encode: for each str get len, append "len#string"; decode: init. empty list, move ptr j until "#", convert int(i:j), move i to char after "#", extract len chars - orig. str, append extracted str to result, move i forward by len to continue decoding the next segment)
    # TC: O(m + n); for each encode()/decode() fun. call
    # SC: O(m + n); for each encode()/decode() fun. call

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length 
            res.append(s[i:j])
            i = j
        return res

class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += s
            res += "\n"
        return res

    def decode(self, s: str) -> List[str]:
        arr = []
        ch = ""
        for c in s:
            if c != "\n":
                ch += c
            else:
                arr.append(ch)
                ch = ""
        return arr
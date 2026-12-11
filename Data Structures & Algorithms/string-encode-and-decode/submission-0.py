class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ' '.join(strs)
        return res
    def decode(self, s: str) -> List[str]:
        res = s.split(' ')
        return res

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = defaultdict(list)
        for string in strs:
            count = [0] * 26
            for c in string:
                index = ord(c) - ord('a')
                count[index] += 1
            hash_map[tuple(count)].append(string)

        return list(hash_map.values())
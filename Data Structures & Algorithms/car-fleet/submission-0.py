class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        num_fleets = len(position) - 1

        pair = [[p, s] for p, s in zip(position, speed)]
        pair.sort()

        for i in range(len(pair) - 1):
            if (target - pair[i][0]) / (pair[i][1]) < (target - pair[i + 1][0]) / (pair[i + 1][1]):
                num_fleets -= 1

        return num_fleets
class Solution:
    def isHappy(self, n: int) -> bool:
        summ = n
        sett = set()

        while (True):
            if summ in sett:
                return False
            sett.add(summ)

            s = str(summ)
            lst = [int(c) for c in s]

            summ = 0
            for num in lst:
                summ += num**2
            
            if summ == 1:
                return True
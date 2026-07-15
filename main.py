class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        o=e=0
        for i in range(n*2):
            if i%2==0:
                e+=i
            else:
                o+=i
        return math.gcd(e,o)

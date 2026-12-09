class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r
    
        while l <= r:
            mid = (l + r)//2
            eat_in = 0
            for pile in piles:
               eat_in += math.ceil(pile/mid)
            if eat_in <= h:
                res = min(res, mid)
                r = mid - 1
            else:
                l = mid + 1

        return res



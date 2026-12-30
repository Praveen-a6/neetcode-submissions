class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        slow=0
        fast=1
        curr_prof=0
        max_prof=0
        while fast < len(prices):
            curr_prof=prices[fast]-prices[slow]
            max_prof=max(max_prof,curr_prof)

            if prices[fast]<prices[slow]:
                slow=fast

            fast+=1
        return max_prof

            
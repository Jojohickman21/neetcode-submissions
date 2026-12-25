class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        k = 1
        i = 0
        max_sum = 0
        if n == 1:
            return 0

        while i + k < n:
            
            curr_sum = prices[i+k] - prices[i]
            max_sum = max(curr_sum,max_sum)
            if curr_sum < 0:
                i += 1
                k = 1
            else:
                k += 1
            
        return max_sum
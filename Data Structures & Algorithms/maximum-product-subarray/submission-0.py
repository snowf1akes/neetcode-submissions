class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        #keep track of most positive and most negative values --> if two large negatives --> equals a big positive 
        res = nums[0] 
        curMax, curMin = 1, 1

        
        for n in nums:
        
            tmp = curMax * n
            curMax = max(n * curMax, n * curMin, n)
            curMin = min(tmp, n * curMin, n)
            res = max(res, curMax) 

        return res





        


        
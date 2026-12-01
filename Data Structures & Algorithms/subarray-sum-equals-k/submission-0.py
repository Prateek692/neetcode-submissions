class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        currentSum = 0
        prefix_sum = {0:1}
        for i in nums:
            currentSum += i 
            diffSum = currentSum - k
            res += prefix_sum.get(diffSum,0)
            prefix_sum[currentSum] = prefix_sum.get(currentSum,0) + 1
        
        return res
        
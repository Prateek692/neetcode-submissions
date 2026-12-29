class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        i = 0
        j = len(nums) - 1
        while i < j:
            if nums[i] + nums[j] == target:
                res.append(i+1)
                res.append(j+1)
                break
            elif nums[i]+nums[j] > target:
                j -= 1
            else:
                i += 1
        return res


        
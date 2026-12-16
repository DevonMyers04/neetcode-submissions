class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        list = []
        for i, n in enumerate(nums):
            sum = target - n

            for j, x in enumerate(nums):
                if x == sum and j != i:
                    list.append(i)
                    list.append(j)
                    return list

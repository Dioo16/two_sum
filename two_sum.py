from typing import List 
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums = [number for number in nums if number < target]
        nums_dict = {index: numbers for index, numbers in enumerate(nums)}
        value_to_search = None
        indexes = []


        for index, number in nums_dict.items():
            if (target - number) in nums:
                indexes.append(index)
                value_to_search = target-number
                continue

            if value_to_search == number:
                indexes.append(index)

        return indexes


test = Solution()

a = test.twoSum([3,2,4], 6)

print(a)
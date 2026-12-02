'''
Test Cases:
nums = [2,7,11,15]
target = 9
expected output = [0,1]

nums = [8, 1, 4, 6]
target = 10
expected = [2, 3]

nums = [3, 3]
target = 6
expected = [0, 1]

nums = [3, 2, 4]
target = 6
expected = [1, 2]

map = {3 : 0, 2 : 1}
return [1, 2]

Solution:
we know x + y = target
- y = target - x
- hash map that stores: number -> index
- check if complement exists in hashmap 
- if found, return indices

'''

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in map:
                return [map[complement], i]
            map[n] = i

        
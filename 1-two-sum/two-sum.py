class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hashmap = {}
        for i, num in enumerate(nums):
            coll = target - num
            if coll in hashmap:
                return [i, hashmap[coll]]
            hashmap[num] = i
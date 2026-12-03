class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        coll = {}
        for i,num  in enumerate(nums):
            complement = target - num
            if complement in coll:
                return [i,coll[complement]]
            coll[num] = i
        

        
class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        #If it appears more than 50% of the time, once sorted it is the middle element

        nums.sort()

        return nums[len(nums)//2]

        
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        index = 0

        #Store the difference: index
        for i in range(len(nums)):
            diff = target - nums[i]

            if nums[i] in seen: #we found our combo (return current index and other index)
                index = seen[nums[i]]
                return [index, i]
            #Otherwise we add the current difference with the current index
            seen[diff] = i
        
        return [index, i]
        



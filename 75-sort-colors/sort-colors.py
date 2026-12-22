class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeros = 0
        ones = 0
        twos = 0 

        for i in range(len(nums)):
            if nums[i] == 0:
                zeros+=1
            elif nums[i] == 1:
                ones+=1
            else:
                twos+=1
        
        j = 0
        while zeros>0:
            nums[j] = 0
            j+=1
            zeros-=1
        while ones>0:
            nums[j] = 1
            j+=1
            ones-=1
        while twos>0:
            nums[j] = 2
            j+=1
            twos-=1

        return nums
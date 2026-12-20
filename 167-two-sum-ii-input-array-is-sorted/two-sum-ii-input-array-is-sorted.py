class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1

        while left<right:
            sum = numbers[left] + numbers[right]

            if sum == target:
                return [left+1,right+1]

            if sum > target:
                right-=1
                
            if sum < target:
                left+=1

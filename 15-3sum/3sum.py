class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        num = sorted(nums)
        res = []

        for i in range(len(num)-2):

            if i>0 and num[i]==num[i-1]:
                continue 

            left = i+1
            right = len(num)-1

            while left < right:
                triplet_sum = num[i]+num[left]+num[right]

                if triplet_sum == 0:
                    triplet = [num[i],num[left],num[right]]
                    res.append(triplet)

                    left+=1
                    right-=1

                    while left<right and num[left]==num[left-1]:
                      left+=1
                    while left<right and num[right]==num[right+1]:
                      right-=1


                elif triplet_sum > 0:
                    right-=1
                
                else :
                    left+=1
        return res
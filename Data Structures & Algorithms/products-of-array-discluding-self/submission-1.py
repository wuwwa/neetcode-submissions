class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left = 1
        right = 1
        leftArr, rightArr = [0] * len(nums), [0] * len(nums)
        for i in range(len(nums)):
            j = -i - 1
            leftArr[i] = left
            rightArr[j] = right
            #print(leftArr, rightArr)

            left *= nums[i]
            right *= nums[j]

        
        return [l*r for l, r in zip(leftArr, rightArr)]

            
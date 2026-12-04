class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        largest = 0
        

        self.count = 0
        for num in nums:
            if num not in seen:
                continue
            seen.remove(num)

            self.count = 0

            currUp = num + 1
            currDown = num -1
            
            while currUp in seen:
                seen.remove(currUp)
                currUp += 1
                self.count += 1
            
            while currDown in seen:
                seen.remove(currDown)
                currDown -= 1
                self.count += 1
            self.count += 1
            
            largest = max(largest, self.count)
        
        return largest

            
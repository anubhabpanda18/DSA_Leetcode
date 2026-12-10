class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        n=len(nums)
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        for i,j in freq.items():
            if j>=2:
                return i
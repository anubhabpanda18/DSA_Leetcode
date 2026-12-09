class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums) != len(set(nums))

        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        for i,j in freq.items():
            if j >=2:
                return True
        return False
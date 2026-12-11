class Solution:
    def search(self, nums: list[int], target: int) -> int:
        return self.helper(nums, target, 0, len(nums)-1)


    def helper(self, nums, target, left, right):
        mid = (left+right)//2
        if nums[mid] == target:
            return mid
        elif left >= right:
            return -1
        elif nums[mid] < target:
            return self.helper(nums, target, mid+1, right)
        else:
            return self.helper(nums, target, left, mid-1)
        
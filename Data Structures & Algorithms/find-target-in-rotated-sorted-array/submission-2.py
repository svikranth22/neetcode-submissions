class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        m = -1
        while (l <= r):
            m = (l + r)//2
            print("b",l, m, r)
            if nums[m] == target:
                return m
            # check if left side is sorted and if target is within left side range
            if nums[l] <= nums[m]:
                if target >= nums[l] and target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if target > nums[m] and target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
            print("a",l, m, r)
        return -1
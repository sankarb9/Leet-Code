class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        a = []

        for i in range(len(nums)):

            # Skip duplicate first elements
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l = i + 1
            r = len(nums) - 1

            while l < r:
                sum1 = nums[i] + nums[l] + nums[r]

                if sum1 > 0:
                    r -= 1

                elif sum1 < 0:
                    l += 1

                else:
                    a.append([nums[i], nums[l], nums[r]])

                    l += 1
                    r -= 1

                    # Skip duplicate left elements
                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    # Skip duplicate right elements
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1

        return a
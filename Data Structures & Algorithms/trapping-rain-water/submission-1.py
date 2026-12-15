class Solution(object):
    def trap(self, arr):
        left = 0
        right = len(arr) - 1

        left_max = 0
        right_max = 0
        max_cap = 0

        while left <= right:

            if arr[left] <= arr[right]:

                if arr[left] >= left_max:
                    left_max = arr[left]
                else:
                    max_cap += left_max - arr[left]

                left += 1

            else:

                if arr[right] >= right_max:
                    right_max = arr[right]
                else:
                    max_cap += right_max - arr[right]

                right -= 1

        return max_cap


obj = Solution()
print(obj.trap([4, 2, 0, 3, 2, 5]))
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left = 0
        right = len(nums)-1

        while left != right:

            i = (left+right)//2

            if nums[i] <= nums[-1]:
                right = i

            else:
                left = i + 1

        offset = left

        ans = nums[left:] + nums[:left]

        left = 0
        right = len(ans)-1

        while left != right:
            i = (left+right)//2

            if ans[i] == target:
                left  = i
                break
            elif ans[i] < target:
                left = i + 1
            else:
                right = i-1
        # print(left,right,i)
        # print(ans)
        print(left,offset)
        print(ans[left])

        if ans[left] == target:
            if len(nums) == 1:
                return 0
            return ((left + offset)%6)
        return -1
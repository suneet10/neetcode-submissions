class Solution:
    def canJump(self, nums: List[int]) -> bool:

        if len(nums) == 1:
            return True

        if sum(nums) == 0:
            return False
        
        q = [nums[0]]
        i = nums[0]
        while q != [] and q[0] != 0:

            if i >= len(nums)-1:
                return True

            if nums[i] == 0:
                while q != [] and q[-1] == 1:
                    q.pop()
                    i -= 1
                if q == []:
                    break
                q[-1] -= 1
                i -= 1
                # if q[-1] == 0 and len(q) > 1:
                #     q.pop()

            else:
                q.append(nums[i])
                i += nums[i]

        return False
            
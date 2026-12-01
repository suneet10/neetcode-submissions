class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s) < 2:
            return len(s)
        
        left = 0
        right = 0
        ans = 0
        dic = {}

        while right < len(s):

            if s[right] not in dic:
                dic[s[right]] = 1
            else:
                left = right
                dic = {s[left]:1}
            ans = max(ans,len(dic))
            right += 1
        print(dic)
        return ans


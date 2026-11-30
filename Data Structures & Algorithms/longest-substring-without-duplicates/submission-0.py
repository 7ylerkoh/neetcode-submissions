class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # charSet = set()
        # left = 0
        # ans = 0

        # for right in range(len(s)):
        #     print(right)
        #     while s[right] in charSet:
        #         charSet.remove(s[left])
        #         left += 1
        #     charSet.add(s[right])
        #     ans = max(ans, right - left + 1)
        # return ans

        mp = {}
        left = 0
        ans = 0

        for right in range(len(s)):
            if s[right] in mp:
                left = max(mp[s[right]] + 1, left)
            mp[s[right]] = right
            ans = max(ans, right - left + 1)
        return ans
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # longest = 0
        # for i in range(len(s)):
        #     count, maxf = {}, 0
        #     for j in range(i, len(s)):
        #         count[s[j]] = 1 + count.get(s[j], 0)
        #         maxf = max(maxf, count[s[j]])
        #         if (j - i + 1) - maxf <= k:
        #             longest = max(longest, j - i + 1)
        # return longest

        longest = 0
        charSet = set(s)

        for c in charSet:
            count = left = 0
            for right in range(len(s)):
                if s[right] == c:
                    count += 1
                while (right - left + 1) - count > k:
                    if s[left] == c:
                        count -= 1
                    left += 1
                longest = max(longest, right - left + 1)
        return longest

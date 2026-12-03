class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "" or len(s) < len(t):
            return ""
        
        countT, window = {}, {}
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        have, need = 0, len(countT)
        res, resLen = [-1, -1], float("infinity")
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in countT and window[c] == countT[c]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l : r + 1] if resLen != float("infinity") else ""

        # if not t or len(t) > len(s):
        #     return ""

        # # need[c] = how many more c's the window still owes.
        # # Every char in s gets a key, so lookups never miss.
        # # Chars not in t start at 0 and go negative (extras).
        # need = dict.fromkeys(s, 0)
        # for c in t:
        #     if c not in need:        # t has a char s doesn't contain
        #         return ""
        #     need[c] += 1

        # missing = len(t)             # total chars still owed, duplicates included
        # best_l, best_len = 0, len(s) + 1
        # l = 0

        # for r, c in enumerate(s):
        #     if need[c] > 0:          # this char was actually owed
        #         missing -= 1
        #     need[c] -= 1

        #     if missing == 0:
        #         # Drop extra chars from the left until s[l] is required
        #         while need[s[l]] < 0:
        #             need[s[l]] += 1
        #             l += 1
        #         if r - l + 1 < best_len:
        #             best_l, best_len = l, r - l + 1
        #         # Drop s[l] on purpose and look for a shorter window
        #         need[s[l]] += 1
        #         missing += 1
        #         l += 1

        # return "" if best_len > len(s) else s[best_l:best_l + best_len]

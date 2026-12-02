class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s1 = "abc"
        # s2 = "lecabee"
        if len(s1) > len(s2):
            return False
        
        s1_map = {}
        for c in s1:
            s1_map[c] = 1 + s1_map.get(c, 0)
        
        # left, right = 0, len(s1) - 1
        s1_length = len(s1)
        for i in range(len(s2) - s1_length + 1):
            print(i)
            sub_string = s2[i : i + s1_length]
            if not set(s1) - set(sub_string):
                sub_string_map = {}
                for c in sub_string:
                    sub_string_map[c] = 1 + sub_string_map.get(c, 0)
                is_permutation = True
                for c in sub_string_map:
                    if sub_string_map.get(c, 0) != s1_map.get(c, 0):
                        is_permutation = False
                        break
                if is_permutation:
                    return is_permutation
        return False
        
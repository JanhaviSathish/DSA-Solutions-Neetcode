class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = {}
        n = len(s)
        max_freq = 0
        max_len = 0
        left = 0

        for right in range(n):
            # 1. Add current character to window and update max_freq
            hm[s[right]] = hm.get(s[right], 0) + 1
            max_freq = max(max_freq, hm[s[right]])

            # 2. Shrink window from the left if replacements needed > k
            while (right - left + 1) - max_freq > k:
                hm[s[left]] -= 1
                left += 1

            # 3. Update the longest valid window found so far
            max_len = max(max_len, right - left + 1)

        return max_len

            





            
        








        
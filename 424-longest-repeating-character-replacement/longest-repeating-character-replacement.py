class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        right = 0
        freq = {}
        max_freq = 0  # to track the highest frequency of the character in the window
        max_len = 0

        while right < len(s):
            if s[right] not in freq:
                freq[s[right]] = 0
            freq[s[right]] += 1

            max_freq = max(max_freq, freq[s[right]])   

            while (right - left + 1) - max_freq > k:
                freq[s[left]] -= 1
                if freq[s[left]] == 0:
                    del freq[s[left]]
                left+=1

            max_len = max(max_len, right - left + 1)

            right+=1

        return max_len      
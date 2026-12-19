class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        freq = {}
        low = 0
        high = 0
        maxlen = 0
        n = len(s)

        while high < n:
            if s[high] not in freq:
                freq[s[high]] = 0
            freq[s[high]] += 1

            windowl = high - low + 1

            while len(freq) < windowl:
                freq[s[low]] -= 1
                if freq[s[low]] == 0:
                    del freq[s[low]] 
                low +=1
                windowl = high - low + 1

            if len(freq) == windowl:
                maxlen = max(maxlen, high - low + 1)
            
            high += 1

        return maxlen


            

        
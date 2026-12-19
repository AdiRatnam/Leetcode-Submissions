class Solution:
    def totalFruit(self, fruits: list[int]) -> int:

        left = 0 
        right = 0
        freq = {}
        maxf = 0

        while right < len(fruits):
            if fruits[right] not in freq:
                freq[fruits[right]] = 0

            freq[fruits[right]] +=1

            while len(freq) > 2:
                freq[fruits[left]] -= 1

                if freq[fruits[left]] == 0:
                    del freq[fruits[left]]

                left +=1

            if len(freq) <= 2:
                maxf = max(maxf, right - left + 1)

            right +=1 

        return maxf





        
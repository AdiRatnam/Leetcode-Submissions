class Solution:
    def isHappy(self, n: int) -> bool:
        def getsum(num):
            digit = total = 0
            while num > 0:
                digit = num % 10
                total += digit*digit
                num = num//10
            return total

        slow = fast = n
        while(fast!= 1):
            slow = getsum(slow)
            fast = getsum(fast)
            fast = getsum(fast)
            if (slow == fast and slow !=1):
                return False

        return True
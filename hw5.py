class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        elif x%10 == 0 and x!=0:
            return False
revnum = 0
orignum = x
        while x>0:
            digit = x % 10
            revnum = revnum * 10 + digit
            x //= 10
        if revnum == orignum:
            return True
        else:
            return False
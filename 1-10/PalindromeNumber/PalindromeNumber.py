class Solution(object):
    def isPalindrome(self, x):
        x = str(x)
        y = ""
        for i in range (len(x)):
            y = y + x[len(x)-i-1]
        if x==y:
            return True
        else:
            return False
        
        

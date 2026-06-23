class Solution(object):
    def lengthOfLastWord(self, s):
        s = " " + s
        poprzedni = " "
        output = 0 # długość słowa
        czyZaczeto = False
        for i in range(len(s)):
            
            index = len(s)-i-1
            if poprzedni == " " and s[index] != " ":
                czyZaczeto = True
                output+=1
            elif s[index] != " ":
                output +=1
            elif s[index] == " " and czyZaczeto == True:
                return output
            poprzedni = s[index]
            

    print(lengthOfLastWord(0, "BTC to the moon"))
            

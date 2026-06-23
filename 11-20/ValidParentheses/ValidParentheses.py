class Solution(object):
    def longestCommonPrefix(self, strs):
        output = ""
        shortest = min(strs, key=len)
        bufor = False
        for i in range(len(shortest)):
            for j in range(len(strs)):
                if shortest[i] == strs[j][i]:
                    bufor = True
                else:
                    bufor = False
                    break
            if bufor == True:
                output = output+shortest[i]
            else:
                break
        return output

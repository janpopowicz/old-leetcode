class Solution(object):
    def strStr(self, haystack, needle):
        x = 0
        for i in range(len(haystack)):
            if haystack[i]==needle[0]:
                for j in range(len(needle)):
                    if i+j < len(haystack):
                        if haystack[i+j] == needle[j]:
                            x+= 1
                if x == len(needle):
                    return i
                x = 0
        return -1

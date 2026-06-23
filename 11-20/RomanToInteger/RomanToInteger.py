def reverse(x):
        output = ""
        for i in range(len(x)):
            output = output + x[len(x)-i-1]
        return(output)

class Solution(object):
    
    
    
    
    def intToRoman(self, x):
        x = str(x)
        x = reverse(x)

        output = ""

        lista_jednosci=["", "I", "II", "III", "VI", "V", "IV", "IIV", "IIIV", "XI"]
        lista_dziesiatek=["", "X", "XX", "XXX", "LX", "L", "XL", "XXL", "XXXL", "CX"]
        lista_setek=["", "C", "CC", "CCC", "DC", "D", "CD", "CCD", "CCCD", "MC"]
        lista_tysiecy=["", "M", "MM", "MMM", "MMMM", "MMMMM", "MMMMMM", "MMMMMMM", "MMMMMMMM", "MMMMMMMMM"]


        for i in range(len(x)):
            y=int(x[i])
            if i ==0:
                output = output+lista_jednosci[y]
            if i==1:
                output = output+lista_dziesiatek[y]
            if i==2:
                output = output+lista_setek[y]
            if i==3:
                output = output+lista_tysiecy[y]
        output=reverse(output)
        return(output)

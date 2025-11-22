sr = input('输入哈基密文: ')
ls = ""
a = 0
jg=""

for i in sr:
    a += 1
    ls += i
    if a % 5 == 0:
        num = int(ls, 2)
        if num == 1:
            jg += "a"
        elif num == 2:
            jg += "b"
        elif num == 3:
            jg += "c"
        elif num == 4:
            jg += "d"
        elif num == 5:
            jg += "e"
        elif num == 6:
            jg += "f"
        elif num == 7:
            jg += "g"
        elif num == 8:
            jg += "h"
        elif num == 9:
            jg += "i"
        elif num == 10:
            jg += "j"
        elif num == 11:
            jg += "k"
        elif num == 12:
            jg += "l"
        elif num == 13:
            jg += "m"
        elif num == 14:
            jg += "n"
        elif num == 15:
            jg += "o"
        elif num == 16:
            jg += "p"
        elif num == 17:
            jg += "q"
        elif num == 18:
            jg += "r"
        elif num == 19:
            jg += "s"
        elif num == 20:
            jg += "t"
        elif num == 21:
            jg += "u"
        elif num == 22:
            jg += "v"
        elif num == 23:
            jg += "w"
        elif num == 24:
            jg += "x"
        elif num == 25:
            jg += "y"
        elif num == 26:
            jg += "z"
        else:
            jg += "?" 
        ls = ""  

print(jg)
name = "Ramu"
math=90
science=87
english=76
total= 0
avg = 0

def total():
    total = math+science+english
    return total

def avg():
    avg = total/3
    return avg



print(name , " got total marks of  " , total , "average percentage is " , avg)
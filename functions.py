def greet(name):
    print("Welcome to the Python Programming",name)
    #print("Get Ready for an exciting journey")


""" 
greet("Ganesh")
greet("Rahul")
greet("NIkhita")
 """

def calculate_total(price, quantiy,dicount):
    total =(price*quantiy)
    result=total-dicount
    return result



result= calculate_total(500,20,1000)

print(result)
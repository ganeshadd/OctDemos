#Inputs & File Handiling

#print("Let's take input and print it")

#name =input("Enter You Name :")

#print(f"Hi ,{name}  :")
#Lower case
def process_lower(Fileinput):
    print("I am in process lower fucntion")
    lowerCase=Fileinput.upper()
    return lowerCase

#Open the file
fileName =input("Enter the file Name :")
file=open(f"{fileName}","r")

#read the file
content =file.read()

print("Raw Content: ", content)

result =process_lower(content)
print("Converted Content: ", result)

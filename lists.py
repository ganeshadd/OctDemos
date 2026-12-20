# List Session

list1 =["apple","Banana","Orange","apple"]
list2=[2,5,7,9,11]
list3=["apple",True,5]

#print(type(list3))


#employee ={["Ganesh",10,True],["Ganesh1",11,True]}
#Name,EmpId,Age,Id,isemployed
#Ganesh,10,25,199,true

employee1=[{
    "Name":"Ganesh",
    "EmpId":10,
    "IsPermanent":True
},
{
    "Name":"Ganesh1",
    "EmpId":11,
    "IsPermanent":True
},
{
    "Name":"Swathi",
    "EmpId":12,
    "IsPermanent":True
},
{
    "Name":"Ravi",
    "EmpId":13,
    "IsPermanent":True
}
]

x=1000
if (x>5): #if true
   print(x)
   for emp in employee1:
      x= x+500
      print(x)
      print((emp["Name"]))
      #x= x+500


#else:
    #print("Nothing to Print")

#for x in employee1:
      #print((x["Name"]))    
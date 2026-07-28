
#Traffic light work in simple ways(example of conditonal statements)
light = input("light: ")
if (light  == "red"):
    print("stop")
elif(light == "yellow"):
    print("look")
elif(light == "green"):
    print("go")
else:
    print("light is broken")


# #Grades of students
# marks = input("marks : ")
# if(marks >= 90):
#     print("A")
# elif(marks >= 80 and marks < 90):
#     print("B")
# elif(marks >= 70 and marks < 80):
#     print("C")
# else:
#     print("D")


#Practice Question
A = int(input ("A = "))
G = input("M/F : ")
if((A == 1 or A == 2) and G == "M"):
    print("fee is 100")
elif(A ==3 or A == 4 or G =="F"):
    print("fee is 200")
elif(A == 5 and G =="M"):
    print("fee is 300")
else:
    print("no fee")
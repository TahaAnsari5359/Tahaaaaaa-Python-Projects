
#--------------------comments in python--------------------#

# Hiii this is a single line comment in python

''' Hiii this is a 
multiline comment in python
'''

# -----------------------Variables in python--------------------

name = "Taha5359"
age = 18
classs = "SYBSC sc"

# ------------------------ Operators in python -------------------

#Arithmetic Operator
print("Addition operator - 2+2 = ", 2+2)
print("subtraction operator - 2-2 = ", 2-2)
print("multiplication operator - 2*2 = ", 2*2)
print("division operator - 2/2 = ", 2/2)
print("exponential operator - 2**2 = ", 2**2)
print("flor division operator - 2//2 = ", 2//2)

#Logical operator


#comparision operator


#bitwise operator


# --------------------------- List in python -------------------------

nums = [1,2,3,4,5,6,7,8,9]

print(nums[0]) #acessing 1st element of a list
nums[2] = 2.5 #replacing 3 with 2.5
print(nums)

print(nums[1:4])

list2 = ["bmw","ninja","porsche","ducati"]
list2.append("Innova")
print(list2)
list2.insert(2,"KIA")
print(list2)
list2.remove("KIA")
print(list2)

print(len(list2))
print(max(list2))
print(min(list2))

# ---------------------------- Tuple in python ------------------------

tup = (1,2,3,4,5)
print(tup[0])
print(tup)

#converting tuple to list
listss = list(tup)
print(listss)
print(type(listss))


# ---------------------------- Dictionaries ---------------------


my_dict = {"Taha":18, "aff":21, "adin":10,}
print(my_dict["Taha"])
my_dict["Taha"] = "22"
print(f"Updated Dict Name{my_dict}")

print(my_dict.keys())
print(my_dict.values())


# ----------------------------- If-Else-Elif Statements------------------

taking_input = int(input("Enter number: "))
if taking_input >= 18:
    print("you can get Driving license")
elif taking_input <18:
    print("Sorry You cannot get license")

else:
    print("Something went wrong")


# -------------------------------- Loops in python -----------------------------


for i in range(0,100):
    print(i)

# Iterating list
for item in nums:
    print(item)

#while loop

i = 1
while (i<=5):
    print(i)
    i+=1


# ------------------------------- Functions ---------------------------

def avg(num1 , num2):
    return (num1 + num2/ 2)
    
print(avg(2,3))
# --------------------------------- Strings----------------------

#String slicing
string1 = "Hii this is me Taha"
print(string1[0:5])
print(string1[-2:])
print(string1[:-2])

print(string1.capitalize())
print(string1.find("i"))

print(string1.replace("this","that"))

# ---------------------------------- File IO --------------------------------

# writing on a file
file1 = open("taha.txt","wb")
print(file1.mode)
print(file1.name)
file1.write(bytes("Hii this is mee Taha","UTF-8"))
file1.close()

#reading on a file

file2 = open("taha.txt","r+")
txt_to_read = file2.read()
print(txt_to_read)


# ---------------------------- object orianted programming (oop)---------------

class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id


e1 = Employee("Taha",1)
print(e1.name)
print(e1.id)









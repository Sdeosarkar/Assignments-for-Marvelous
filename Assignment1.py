# 1 . Write a Program to Display Value

#value 

x = 4
print(type(x))
print(id(x))

#   2  --------------------


a = 10
b = 20

a = [10]
b = [20]

print(id(a))

#  3 --------------------------

# id function return Memeory Address

a = 10
b = 10 
print(id(a))
print(id(b))

# yes the same value holding by different variables return the same value

# 4 -------------------

#  getsizeof() returns memeory address 
# memory address is differnet for differnet data types because size of data types is differnet for everyone.


# 5 ---------------------
a = 10 
b =  10 

print(id(a)) == id(b)
# because it's holding the same value 


# 6 ----------------

a = int(input())
b = int(input())

c =a + b
d = a - b
e = a * b
f = a/b 

print("Addition is ", c)
print("Sub is ", d)
print("Multiplication is ", e)
print("Division is ", f)

# 7 ------------------------
# input() always return a string because it accept everything as string
a = int(input())  # You can conver by placing datatype before the input()

# 8 ------------------------------

x = input("Enter a number ",)
print(type(x))

# type will be <'str,> 
#because input accept everything as string

# 9 --------------------------------

a = print(input("Enter our Name :", ))
b = print(int(input("Enter your age : ", )))
c = ( 1)
print(c)
print("Hello", a , ", you will turn ", a , "next year")

# 10 -----------------------------------

print("10" + "20")
print(10+20)

# when it is in double quote it consider the data as string and wothout the quote it consider as interger
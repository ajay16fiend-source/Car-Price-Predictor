# # # name = input ("what is your Name: ")
# # # print("Hello "+ name)
# # # age = input("What is your Age: ")
# # # print("Your age is "+ age)
# # # Height = input("What is your height: ")

# # print("Your height is "+ Height +"cm")

# # a = 15 
# # b = 20
# # print(a+b)

# # print(int(float(a)) +int(b))

# # print(a*b)


# # print(float(a+b))

# # Ind_Score = 400
# # Aus_Score = 399
# # if Ind_Score >= Aus_Score:
# #     print("India won the Match")
# # elif Ind_Score <= Aus_Score:
# #     print("India is about to lose")
# # else:
# #     print("Australia won the match")

# # if 10 != 10:
# #     print("The numbers are equal")
# # else:
# #     print("The numbers are not equal")

# # v = 20
# # if v %2==0:
# #     print("It is even") 
# # else:
# #     print("It is not even")

# # list = [10,20,22,30,40]
# # list1 = [1,2,3,4,5,6]
# # for i in list:
# #     for j in list1:
# #         print(i+j)

# x = 4+3%5
# print(x)

# # x=53%24
# # print(x)

# # a= 2**(3**2) 
# # (2**3)**2 
# # 2**3**2
# # print(a)

# # In= 25
# # print(In)

# # b = 5*1**5
# # print(b)

# # # a b c = 1000 2000 3000
# # # print(a b c)

# # x = 1
# # x<<2
# # print(x)
# # print(len(["Hello"]))

# # print("Hello {0[0]} and {0[1]}".format(('foo', 'bin'))) 
# # a = [1,2,3,4,5,6]
# # print(len(a))

# # z = 31**3
# # print(z)
# # nums=[2,7,11,15]
# # target = 9

# # class Solution:
# #     nums=[2,7,11,15]
# #     target = 9
# #     def twoSum(self, nums: list[int], target: int) -> list[int]:
# #         for i in range(len(nums)-1):
# #             for j in range(i+1, len(nums)):
# #                 if nums[i]+nums[j] == target:
# #                     return[i,j]
# #         return[]

# def remove_duplicates(lst):
#     return list(set(lst))

# remove_duplicates([10,20,10,30,40,50,50,50,60])


num = 20
if num > 10:
    print("The number is Positive.")
elif num < 10:
    print("The number is Negative.")
else:
    print("Zero")

num1 = int(input("Enter a number: "))
if num1 % 2 == 0:
    print("the number is even")
else:
    print("the number is Odd")

num2 = 8
sum1 = 0
for i in range(num2+1):
    sum1+= i
print(sum1)

num3, sum2 = 5, 0
for i in range(num3+1):
    sum2+=i
print(sum2)

numm, numm1 = 2,5
summ = 0
for i in range(numm,numm1+1):
    summ+=i
print(summ)

gr1, gr2, gr3=20, 30, 10
if gr1 >= gr2 and gr1>= gr3:
    print(gr1)
elif gr2 >= gr1 and gr2>= gr3:
    print(gr2)
else:
    print(gr3)

num01 = input("Enter Number: ")
sop = 0

for i in num01:
    sop+= int(i)

print(sop)

num23 = input("Enter Number: ")
sum00 = 0

for i in num23:
    sum00 = sum00 + int(i)

print(sum00)

#Pallindrome
def pallindrome_s(s):
    s = str(s)
    return  s == s[::-1]
print(pallindrome_s(1221))


#Power of the number
def nompower(nom,power):
    return(pow(nom,power))

print(nompower(3,2))

#Factor of a number
number = 91
factors = []

for i in range(1, number + 1):
    if number % i == 0:
        factors.append(i)







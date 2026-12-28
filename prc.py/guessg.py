# import random
# num = random.randint(90,100)

# guess = int(input("Guess the number"))

# while num != guess:
#     if guess > num:
#         print("Your guess is higher")
#     elif guess < num:
#         print("Your guess is lower")
#     guess = int(input("Guess again"))

# print("Great!")

i = 1
while i < 6:
  print(i)
  if i == 5:
    break
  i += 1
else:
    print("dfghj")

i = 0  
while i < 5:  
  print(i)  
  i += 1  
  if i == 3:  
    break  
else:  
    print(0) 

print('123'+str(4))

def function1(var1=2, var2=5): 
  # var1=2                           
  # var3=var1*var2       
  # return var3 var1=3 
  print(function1(var1, var2)) 


stir = "Hello"
immu = stir + "World"
print(immu)


from datetime import date

print("================================")
print("       AGE CALCULATOR")
print("================================")

# Get date of birth from the user
day = int(input("Enter your birth day (DD): "))
month = int(input("Enter your birth month (MM): "))
year = int(input("Enter your birth year (YYYY): "))

# Get today's date
today = date.today()

# Create date of birth
dob = date(year, month, day)

# Check whether date of birth is valid
if dob > today:
    print("Error: Date of birth cannot be in the future.")

else:
    # Calculate age
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    # Adjust negative days
    if days < 0:
        months -= 1
        previous_month = today.month - 1

        if previous_month == 0:
            previous_month = 12
            previous_year = today.year - 1
        else:
            previous_year = today.year

        days_in_month = (
            date(today.year, today.month, 1) -
            date(previous_year, previous_month, 1)
        ).days

        days += days_in_month

    # Adjust negative months
    if months < 0:
        years -= 1
        months += 12

    # Display result
    print("\n================================")
    print("          YOUR AGE")
    print("================================")
    print("Years :", years)
    print("Months:", months)
    print("Days  :", days)
    print("================================")

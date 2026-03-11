# Rent Calculator Program

total_rent = int(input("Enter total house rent: "))
electricity_bill = int(input("Enter electricity bill: "))
food_bill = int(input("Enter total food cost: "))
num_people = int(input("Enter number of people: "))

total_expense = total_rent + electricity_bill + food_bill

rent_per_person = total_expense / num_people

print("Total expense is:", total_expense)
print("Each person should pay:", rent_per_person)
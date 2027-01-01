#TASK – 01  The "Identity vs. Equality" Investigation

# 1.Memory Mapping:
x= 256
y = 256
print(id(x))
print(id(y))

# 2.The Cache Limit:
a = 257
b = 257
print("memory address of a : " , id(a))
print("memory address of b : " , id(b))

# 3.Boolean Identity:
a = 20
b = 30
is_same_identity = (a is b)
is_same_value = (a == b)
print("Same Identity : " , is_same_identity)
print("Same Value : " , is_same_value)

# 4.NoneType Check:
status = None
print("Type of status : " , type(status))
print("Memory address is : " , id(status))

# 5.Output:
a = 30
b = 40
is_same_identity = a is b
is_same_value = a == b
print(f"ID of a: {id(a)}, ID of b: {id(b)}")
print(f"is_same_identity: {is_same_identity}")
print(f"is_same_value: {is_same_value}")


# Task 2: Advanced I/O and Type Casting Pipeline

# 1.Casting:
hourly_rate = float(input("Enter the hourly_rate : "))
hours_worked = float(input("Enter the hours_worked : "))
tax_bracket = float(input("Enter the tax_bracket : "))

# 2.Calculation:
gross_pay = hours_worked * hourly_rate
net_pay = gross_pay - (gross_pay * tax_bracket)
print("\n****Salary Calculations****")
print("Gross pay : " , gross_pay)
print("Net pay : " , net_pay)

# 3.Validation:
print("\n Type of Validation")
print("hourly_rate:" , type(hourly_rate))
print("hours_worked:" , type(hours_worked))
print("tax_bracket:" , type(tax_bracket))
print("gross_pay:" , type(gross_pay))
print("net_pay:" , type(net_pay))

# Task 3: Precision Engineering with F-Strings

#using data from Task2
hourly_rate = float(input("Enter hourly_rate: "))
hours_worked = float(input("Enter hours_worked: "))
tax_bracket = float(input("Enter tax_bracket: "))

# Calculation
gross_pay = hourly_rate * hours_worked
net_pay = gross_pay - (gross_pay * tax_bracket)

# Header
print("OFFICIAL PAYSLIP".center (40 , "="))
print("=" * 40)

# Salary statement
print(f"{'Hourly Rate':<25}₹{hourly_rate:>14,.3f}")
print(f"{'Hours Worked':<25}{hours_worked:>14,.3f}")
print(f"{'Tax Bracket':<25}{tax_bracket:>14,.3f}")
print(f"{'Gross Pay':<25}₹{gross_pay:>14,.3f}")
print(f"{'Net Pay':<25}₹{net_pay:>14,.3f}")
print("=" * 40)

# Task 4: Complex Expressions & Operator Precedence

#Assigning Variables
a=10 
b=5
c=2
d=3
e=2
f=8
g=3

#Evaluating mathematical expression
result = (a+b) * c ** d - e * f / g

#Logical Validation
is_valid = result > 0 and result is not None

#Print the output
print("Final Result = " , result)
print("Is Valid = " , is_valid)

#Task 5: Bitwise Permissions & Flag Manipulation
#Define Flags
Guest = 1
User =2
Admin = 4
Superuser = 8

#Combine permissions using OR(|)
current_access = Guest | User

#Elevate Using Left Shift(<<)
new_secure_level = Admin << 1

#Check the permission using AND(&)
user_bit = current_access & User

#Toggle the permission using XOR(^)
update_access = current_access ^ User

#Print all the results in decimal and Binary
print("\nResult for Binary and decimal:")
print("Guest:" , Guest , bin(Guest))
print("User:" , User , bin(User))
print("Admin:" , Admin , bin(Admin))
print("SuperUser:" , Superuser , bin(Superuser))

print("\n******Operations******")
print("Current Access:" , current_access , bin(current_access))
print("New Secure Level:" , new_secure_level , bin(new_secure_level))
print("User Bit Access:" , user_bit , bin(user_bit))
print("Update Access:" , update_access , bin(update_access))
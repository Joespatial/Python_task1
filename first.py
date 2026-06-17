print("========== Problem 7: String Operations ==========")
proverb = "Slowly, slowly, catches the monkey, African wisdom"
#This code converts the string to uppercase 
print(proverb.upper())
print("")
#Splits into a list using comma as the separator
print(proverb.split(","))
print("")
#Check whether the string contains the word "wisdom"
print(proverb.find("wisdom"))
print("")
#Replace "African wisdom" with "African proverb"
print(proverb.replace("African wisdom","African Proverb"))
print("")
#Count how many times the letter 'o' appears
print(proverb.count("o"))
print("")

print("========== Problem 8: File Opertions ==========")
print("")
#Creates a file 
with open("Crops.txt", "w") as f:
    f.write("Cocoa,Nigeria,320000\n")
    f.write("Coffee,Ethiopia,480000\n")
    f.write("Cassava,Ghana,210000\n")
#Reads and prints each line
with open ("Crops.txt", "r") as f:
    for line in f:
        print(line.strip())

#Calculate and print the total annual production
total = 0
with open("Crops.txt", "r") as f :
    for line in f:
        parts = line.strip().split(",")
        total += int(parts[2])
    print("Total Tonnes:" , total)
#Handles error when file does not exist
try:
    with open ("Crows.txt", "r") as f:
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("File Does Not Exist")



print("========== Problem 9: List Comprehensions ==========")
print("")
temperatures =  [18, 23, 31, 27, 35, 19, 29, 33, 22, 28]
#Converting to Fahrenheit
fahrenheit = [(c*9/5 + 32 for c in temperatures)]
print("New Temperature:", fahrenheit)
#list of only temperatures above 30 degrees Celsius
new_list = [c for c in temperatures if c>30]
print(new_list)
#rounded to the nearest whole number that are between 20 and 29
rounded = [round(c) for c in temperatures in range(20,30)]
print(rounded)

print("========== Problem 10: Error Handling ==========")
print("")
try:
    # Ask user for account balance and withdrawal amount
    balance = float(input("Enter account balance: "))
    withdrawal = float(input("Enter withdrawal amount: "))

    # withdrawal exceeds balance
    if withdrawal > balance:
        raise ValueError("Insufficient funds! You cannot withdraw more than your balance.")

    # Task 33: Calculate and print remaining balance
    remaining = balance - withdrawal
    print(f"Withdrawal successful! Remaining balance: {remaining}")

except ValueError as e:
    # Task 34: Handle invalid number input OR insufficient funds
    print(f"Error: {e}")

finally:
    # Task 35: Always runs no matter what
    print("Transaction attempt completed")



print("Welcome to the Logic Box!")
print("\n")

print("Select a logic operation:")
print("1. Generate a pattern")
print("2. Number analayzer")
print("3. Exit")

while True:
    choice = input("Enter your choice 1/2/3:")
    if choice == '1':
        n = int(input("Enter the number of rows :"))
        for i in    range(1, n+1):
            for j in range(1, i+1):
                print("*", end=" ")
            print()
        print("\n")
    elif choice == '2':
        start_num = int(input("Enter a number:"))
        end_num = int(input("Enter another number:"))
        total_sum = 0
        print("Analyzining numbers")
        for num in range(start_num, end_num+1):
            if num % 2 == 0:
                print(f"{num} is an even number.")
            else:
                print(f"{num} is an odd number.")
            total_sum += num
        print(f"The sum of numbers from {start_num} to {end_num} is: {total_sum}")
        print("\n")
    elif choice == '3':
        print("Exiting the Logic Box. Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
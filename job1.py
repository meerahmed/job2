
number1 = int(input("Enter how many number you want to take in list 1 : "))
list1 = []
list2 = []

for i in range(number1):
    number = int(input(f"Enter the number {i+1}: "))
    list1.append(number)

number2 = int(input("how many number you want to take in list 2: "))

for j in range(number2):
    number = int(input(f"Enter the number {j+1}: "))
    list2.append(number)

numbers = list1+list2

for i in range(len(numbers)):
    for j in range(0, len(numbers)- 1):
        if numbers[j] > numbers[j + 1]:
            # Swap two numbers
            temp = numbers[j]
            numbers[j] = numbers[j + 1]
            numbers[j + 1] = temp

print(numbers)


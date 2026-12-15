user_list = []

for i in range(5):
    while True:
        try:
            user_number = int(input("Enter a whole number between 0 and 9: "))
            if not 0 <= user_number <= 9:
                print("The number must be between 0 and 9")
            else:
                user_list.append(user_number)
                break
        except ValueError:
            print("Please enter a whole number")
        except Exception as e:
            print(f"Something else went wrong: {e}")

highest = None
lowest = None
sum = 0
zero = False

for index, item in enumerate(user_list):
    if highest == None or item > highest:
        highest = item

    if lowest == None or item < lowest:
        lowest = item

    if item == 0:
        zero_index = index
        zero = True

    sum = sum + item

average = sum / 5

print(f"\nYour list is {user_list}\nThe highest entry is {highest}\nThe lowest entry is {lowest}")
print(f"The sum of your values is {sum}\nThe average of your values is {average:.2f}")

if zero:
    print(f"First occurrence of 0 exists at index {zero_index}")
elif not zero:
    print("No 0 exists")
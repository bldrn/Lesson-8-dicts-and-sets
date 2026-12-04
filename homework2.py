# Create an empty dictionary to store each fruit and its count.
fruit_counts = {}
# Ask the user for the first fruit name.
fruit_name = input("შეიყვანეთ ხილის სახელი (ან 'stop' დასასრულებლად): ")

# Keep looping until the user enters exactly "stop".
while fruit_name != "stop":
    # Print the fruit name that was entered.
    print(fruit_name)
    # fruit_counts[fruit_name] uses square brackets to select the dictionary
    # entry whose key is the current fruit name; on the left, it stores the result there.
    # .get(fruit_name, 0) looks up that fruit's current count in the dictionary.
    # The 0 is the default count returned by .get() when the fruit is not in the dictionary yet.
    # + 1 adds one because the user entered this fruit once more.
    fruit_counts[fruit_name] = fruit_counts.get(fruit_name, 0) + 1
    # Ask for another fruit name.
    fruit_name = input("შეიყვანეთ ხილის სახელი (ან 'stop' დასასრულებლად): ")

# Print the dictionary of fruit names and their counts.
print(fruit_counts)


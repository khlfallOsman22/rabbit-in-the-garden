
# Create a 3x3 garden using a nested list
garden = [
    ["🌿", "🌿", "🌿"],
    ["🌿", "🌿", "🌿"],
    ["🌿", "🌿", "🌿"]
]

# Display the welcome message
print("Welcome to my game")

# Display the initial garden
print(f"{garden[0]}\n{garden[1]}\n{garden[2]}")

# Ask the user where they want to move the rabbit
print("Where do you want to move the rabbit 🐇?")

# Get the row and column from the user
position = input("Enter the row and column: ")

# Extract the row and column values
row = position[0]
column = position[1]

# Place the rabbit in the selected position
garden[int(row) - 1][int(column) - 1] = "🐇"

# Display the updated garden
print(f"{garden[0]}\n{garden[1]}\n{garden[2]}")

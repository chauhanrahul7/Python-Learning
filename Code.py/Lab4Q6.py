# Take string input from the user
text = input("Enter a string (lowercase only): ")

# Define the vowels
vowels = "aeiou"

# Initialize index for the while loop
i = 0

# Loop through each character of the string
while i < len(text):
    # Check if the character is NOT a vowel
    if text[i] not in vowels:
        print(text[i])
    
    # Increment the index
    i += 1

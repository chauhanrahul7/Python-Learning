def rovin_speech_copy(speech):
    # Iterate through each character in the string
    for char in speech:
        # Check if the character is 'y' or 'Y'
        if char.lower() == 'y':
            break
        # Print the character without a newline
        print(char, end="")

# Example usage:
input_string = input("Enter the speech: ")
rovin_speech_copy(input_string)

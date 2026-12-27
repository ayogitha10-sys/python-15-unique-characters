# Define a function called solve. Its inputs are text.
def solve(text):
    # Start with empty text.
    result = ""
    # Read the characters from left to right.
    for char in text:
        # Keep a character only on its first appearance.
        if char not in result:
            # Add it to the end of the answer.
            result += char
    # Return the letters in their original order.
    return result


# Run the example only when this file is executed directly.
if __name__ == "__main__":
    # Show the answer. Change this input to practice.
    print(solve('banana'))

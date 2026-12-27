# 15 · Unique characters

Remove repeated characters while keeping the first occurrence of each.

## Worked example

```python
solve('banana')
```

The function returns `'ban'`.

Keep b, then a, then n. The remaining letters a, n and a have all been seen, so skip them.

## Walk through the code

[solution.py](solution.py) explains each step in a comment. The example at the bottom runs when you start the file.

```python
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
```

## Try it yourself

1. What will `solve('')` return?
2. Why can a plain set change the result?

<details>
<summary>Check your answers</summary>

1. `''`
2. A set does not promise insertion order.

</details>

## Run locally

Open a terminal in this folder with Python 3 installed. No extra packages are needed.

```bash
python solution.py
python test_solution.py
```

The first command prints `ban`. The second runs [three checks](test_solution.py). In Jupyter, paste the solution into one cell and press **Shift + Enter**. Change the final example to test another input.

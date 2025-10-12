## **Part A: Python Functions Assignment (10 Marks)***
#### Create a command-line program in a single Python file that implements 6 mathematical and string-processing functions. The program should: 
**Program Flow**
1. Display a menu showing the available functions (1-6)
2. Prompt the user to select a function by entering a number from 1-6
3. Based on the selection, prompt for and collect the required input
4. Execute the selected function and display the result
5. Allow the user to continue with another calculation or exit

**Required Functions**

**1. Perfect Number Sum Calculator**
- Input: Two integers (start and end range)
- Output: Sum of all perfect numbers within the given range (inclusive)
- Note: A perfect number is a positive integer equal to the sum of its proper divisors
- Example: Range 1 to 30 should return 34 (6 + 28 = 34, since 6 and 28 are perfect numbers)

**2. Weight Unit Converter**

- Input: A numeric value
- Direction of conversion ('K' for kilograms to pounds, 'P' for pounds to kilograms)
- Output: Converted weight value rounded to 2 decimal places
- Example: 10 kilograms = 22.05 pounds

**3. Vowel Counter**

- Input: A text string
- Output: Number of vowels in the string
- Note: Should handle both uppercase and lowercase letters
- Example: "Hello World" contains 3 vowels

**4. Average and Range Finder**
- Input: A series of numbers (let the user specify how many numbers they want to enter)
- Output: The average and the range (difference between max and min) of the input
numbers
- Example: Input [5, 2, 9, 1, 7] returns "Average: 4.8, Range: 8"

**5. String Reverser with Word Count**

- Input: A text string
- Output: The reversed string and the number of words in the original string
- Note: Should handle multiple spaces between words
- Example: "Hello World" should return "dlroW olleH" and "Word count: 2"

**6. Specific Word Counter**

Find the number of words from this list ["is", "are", "has", "have"] used in the sample text file.
- Input: A text file from the provided URL:
https://gist.github.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c
- **Note:** You can either:
    - Copy the text content and save it as a local .txt file, then read it
    - Or use Python libraries like urllib to fetch the content directly
   - *(optional/advanced)*
        - Output: Number of occurrences for each word
        - Example: "is": 5, "are": 3, "has": 2, "have": 4

### **Technical Requirements** 

- All input validation must be implemented
- Invalid inputs should be handled gracefully with appropriate error messages
- Each function should be properly documented with docstrings
- The program should continue running until the user chooses to exit

**Sample Program Output**

```
Select a function (1-6):
1. Calculate sum of perfect numbers
2. Convert weight units
3. Count vowels in string
4. Find average and range of numbers
5. Reverse string and count words
6. Count specific words in text file
0. Exit program
```
```
Enter your choice: 3
Enter a string: Hello World
Number of vowels: 3
Would you like to try another function? (y/n):
```

## **Part B: Games (5 Marks)**

### Game 1: Guess Number Game
A number guessing game where the computer randomly selects a number between 1-100 and the player tries to guess it.

**Features:**
- Random number generation between 1-100
- Hints provided (too high/too low)
- Attempt counter
- Input validation
- Multiple rounds allowed

**Sample Output:**
```
I'm thinking of a number between 1 and 100...
Guess the number: 50
Too high! Try again.
Guess the number: 25
Too low! Try again.
Guess the number: 37
Congratulations! You guessed it in 3 attempts.
```

### Game 2: Rock Paper Scissors Game
A text-based Rock Paper Scissors game against a computer opponent.

**Features:**
- Randomized computer choices
- Win/loss/draw tracking
- Input validation for user choices
- Multiple rounds with score keeping
- Clear game rules and feedback

**Sample Output:**
```
Enter your choice (rock/paper/scissors): rock
Computer chose: scissors
You win this round! Rock crushes scissors.

Current Score: You: 1 | Computer: 0 | Draws: 0
```

### Technical Requirements
- Proper game logic implementation
- Input validation throughout
- Clear user feedback and instructions
- Multiple rounds functionality
- Random number generation
- Score tracking (Rock Paper Scissors)
- Attempt counting (Guess Number)

### How to Run
1. Execute the Part B Python file
2. Select game from the menu:
   - `1` for Guess Number Game
   - `2` for Rock Paper Scissors Game
   - `3` to Exit program
3. Follow on-screen instructions for each game

### Games Menu
```
Select a game (1-3):
1. Guess Number Game
2. Rock Paper Scissors Game
3. Exit program
Enter your choice:
```
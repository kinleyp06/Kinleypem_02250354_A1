#  Perfect Number Sum Calculator
def perfect_number_sum():
    try:
        start = int(input("Start number: "))
        end = int(input("End number: "))
        total = 0
        for num in range(start, end + 1):
            total_sum = 0
            for i in range(1, num):
                if num % i == 0:
                    total_sum += i
            if total_sum == num:
                total += num
        print(" Sum of perfect numbers:", total)
    except:
         print("Please enter numbers only")

       
# Weight Unit Converter
def weight_converter():
    try:
        value = float(input("Enter weight: "))
        unit = input("K for kg to pounds, P for pounds to kg: ")
        if unit == 'K':
            result = value * 2.20462
            print(f"{value} kg = {result:.2f} pounds")
        elif unit == 'P':
            result = value * 0.453592
            print(f"{value} pounds = {result:.2f} kg")
        else:
            print("Please enter K or P only")
    except:
         print("Please enter numbers only")


# Vowel Counter
def vowel_counter():
    text = input("Enter text: ")
    count = 0
    for char in text:
        if char.lower() in 'aeiou':
            count += 1
    print("vowels:", count)


# Average and Range Finder
def average_range():
    try:
        n = int(input("How many numbers do you want to enter?: "))
        numbers = []
        for i in range(n):
            num = float(input(f"Enter Number {i+1}: "))
            numbers.append(num)
        total = sum(numbers)
        average = total / n
        num_range = max(numbers) - min(numbers)
        print(f"Average: {average}")
        print(f"Range: {num_range}")
    except:
         print("Please enter numbers only")


# String Reverser with Word Count 
def reverse_count():
    text = input("Enter text: ")
    reversed_text = ""
    for i in range(len(text)-1, -1, -1):
        reversed_text += text[i]
    words = text.split()
    print("Reversed word:", reversed_text)
    print("Number of Words:", len(words))


#Specific Word Counter 
def word_count():
    try:   
        file = open("file.txt", "r")
        data = file.read()
        file.close()
        data = data.lower()
        count1 = 0
        count2 = 0
        count3 = 0
        count4 = 0
        for word in data.split():
            w = word.strip(".,!?")
            if w == "is":
                count1 = count1 + 1
            elif w == "are":
                    count2 = count2 + 1
            elif w == "has":
                    count3 = count3 + 1
            elif w == "have":
                    count4 = count4 + 1
        print("is:", count1)
        print("are:", count2)
        print("has:", count3)
        print("have:", count4)   
    except:
         print("File not found.")


# SELECTION OF CHOICES
print("Select a function (1-6):")
print("1. calculate sum of perfect numbers")
print("2. Convert weight units")
print("3. Count vowels in word")
print("4. Find average and range of numbers")
print("5. Reverse and count Word")
print("6. Count specific words in text file")
print("0. Exit program")

while True:
     choice = input("\nEnter your choice: ")
     if choice == "1":
          perfect_number_sum()
     elif choice == "2":
          weight_converter()
     elif choice == "3":
          vowel_counter()
     elif choice == "4":
          average_range()
     elif choice == "5":
          reverse_count()
     elif choice == "6":
          word_count()
     elif choice == "0":
          print("Goodbye!")
          break
     else:
          print("Please enter 0-6 only")
     again = input("\nWould you ike to try another function? (y/n): ")
     if again.lower() != 'y':
        print("Goodbye!")
        break
    








       
                    

                      
        
               



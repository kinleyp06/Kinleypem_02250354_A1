import random

# GUESS THE NUMBER GAME
def guess_game():
   secret = random.randint(1, 100)
   chances = 0
   print("I,m thinking of a number between 1 and 100...")
   
   while True:
      try:
         guess = int(input("Guess the number: "))
         chances += 1

         if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100")
         elif guess < secret:
            print("Too low! Try again.")
         elif guess > secret:
            print("Too high! Try again.")
         else:
            print(f"Congratulations! You guess it in {chances} attempts.")
            break
      except ValueError:
         print("Please enter a valid number!")

# ROCK PAPER SCISSORS GAME
def rock_paper_scissors():
   choices = ["rock", "paper", "scissors"]
   wins = 0
   losses = 0
   draws = 0

   print("Let's play Rock paper scissors!")
   print("Type 'quit' to stop playing")

   while True:
      print(f"\ncurrent score - wins: {wins}, losses:{losses}, draws:{draws}")
      player_choice = input("Enter your choice (rock/paper/scissors): ").lower()
      
      if player_choice == "quit":
        print("Thank you for playing!")
        break
      if player_choice not in choices:
        print("Invalid choice! Please enter rock, paper, or scissors.")
        continue
      
      computer_choice = random.choice(choices)
      print(f"Computer chose: {computer_choice}")

      # WHO WON THE GAME?
      if player_choice == computer_choice:
        print("It's a tie!")
        draws += 1
      elif (player_choice == "rock" and computer_choice == "scissors") or \
           (player_choice == "paper" and computer_choice == "rock") or \
           (player_choice == "scissors" and computer_choice == "paper"):
            print("You win this round!")
            wins += 1
      else: 
        print("You lost this round!")
        losses += 1
        
        
        # PLAY AGAIN?
        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again != 'y':
         print(f"Final score - wins: {wins}, losses: {losses}, draws: {draws}")
         break

# SELECTION OF GAME
print("\n" + "="*40)
print("Select a game (1-3):")
print("1. Guess the number game")
print("2. Rock paper scissors game")
print("3. Exit game")
print("="*40)

while True:
    choice = input("Enter your choice: ")
    if choice == "1":
         guess_game()
    elif choice == "2":
         rock_paper_scissors()
    elif choice == "3":
         print("Thank you for playing, Goodbye!")
         break
    else:
         print("Invalid choice! please enter 1 or 2 or 3.")
        
    


         
        
          
import random

def get_computer_choice():
    """Generates a random choice for the computer."""
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user_choice, computer_choice):
    """Determines the winner based on game rules."""
    if user_choice == computer_choice:
        return 'tie'
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'scissors' and computer_choice == 'paper') or \
         (user_choice == 'paper' and computer_choice == 'rock'):
        return 'win'
    else:
        return 'lose'

def play_game():
    """Main game loop, including score tracking and play-again functionality."""
    user_score = 0
    computer_score = 0
    
    print("Welcome to Rock, Paper, Scissors!")

    while True:
        # Prompt user input
        user_input = input("\nEnter your choice (rock, paper, or scissors): ").lower()
        if user_input not in ['rock', 'paper', 'scissors']:
            print("Invalid choice. Please enter rock, paper, or scissors.")
            continue

        # Computer selection
        computer_choice = get_computer_choice()
        
        # Determine winner
        result = determine_winner(user_input, computer_choice)

        # Display result
        print(f"\nYou chose: {user_input}")
        print(f"Computer chose: {computer_choice}")

        if result == 'win':
            print("🎉 You win this round! 🎉")
            user_score += 1
        elif result == 'lose':
            print("😭 You lose this round. 😭")
            computer_score += 1
        else:
            print("🤝 It's a tie! 🤝")

        # Score Tracking
        print(f"\nScoreboard -> Your Score: {user_score} | Computer Score: {computer_score}")

        # Play Again
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing! Final scores:")
            print(f"You: {user_score}, Computer: {computer_score}")
            break

play_game()
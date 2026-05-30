import random
from colorama import init, Fore, Style

init(autoreset=True)

choices = ["rock", "paper", "scissors"]


def winner(player, computer):
    if player == computer:
        return "tie"
    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        return "player"
    else:
        return "computer"


print(Fore.CYAN + "🎮 Welcome to Rock Paper Scissors!")

name = input(Fore.GREEN + "Enter your name: ")

player_score = 0
computer_score = 0

while True:
    print("\nChoose: rock, paper, scissors")
    player_choice = input(Fore.YELLOW + "Your choice: ").lower()

    if player_choice == "exit":
        break

    if player_choice not in choices:
        print(Fore.RED + "Invalid choice!")
        continue

    computer_choice = random.choice(choices)

    print(Fore.BLUE + f"Computer chose: {computer_choice}")

    result = winner(player_choice, computer_choice)

    if result == "player":
        print(Fore.GREEN + f"{name} wins this round! 🎉")
        player_score += 1
    elif result == "computer":
        print(Fore.RED + "Computer wins this round! 🤖")
        computer_score += 1
    else:
        print(Fore.YELLOW + "It's a tie! 🤝")

    print(Fore.CYAN +
          f"Score -> {name}: {player_score} | Computer: {computer_score}")

print("\n🏆 Final Score")
print(Fore.GREEN + f"{name}: {player_score}")
print(Fore.RED + f"Computer: {computer_score}")

if player_score > computer_score:
    print(Fore.GREEN + "Congratulations! You won the match! 🎉")
elif computer_score > player_score:
    print(Fore.RED + "Computer won the match! Better luck next time.")
else:
    print(Fore.YELLOW + "The match ended in a tie!")

print(Fore.CYAN + "Thanks for playing! 👋")

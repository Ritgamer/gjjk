# rock_paper_scissors.py
import random

CHOICES = ["rock", "paper", "scissors"]

def winner(p1, p2):
    """Return 'player', 'computer', or 'tie' depending on p1 vs p2."""
    if p1 == p2:
        return "tie"
    # rock beats scissors, scissors beats paper, paper beats rock
    wins = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock",
    }
    return "player" if wins[p1] == p2 else "computer"

def get_user_choice():
    """Prompt user until a valid choice is entered."""
    while True:
        choice = input("Choose (rock/paper/scissors or r/p/s): ").strip().lower()
        # accept shortcuts
        if choice in ("r", "rock"):
            return "rock"
        if choice in ("p", "paper"):
            return "paper"
        if choice in ("s", "scissors", "scissor"):
            return "scissors"
        print("Invalid choice. Try again.")

def play_round():
    user = get_user_choice()
    comp = random.choice(CHOICES)
    print(f"You chose: {user}   |   Computer chose: {comp}")
    result = winner(user, comp)
    if result == "tie":
        print("It's a tie!\n")
    elif result == "player":
        print("You win this round!\n")
    else:
        print("Computer wins this round!\n")
    return result

def play_best_of(n):
    """Play best of n rounds (n must be odd)."""
    if n % 2 == 0:
        raise ValueError("n must be odd for a best-of series.")
    needed = n // 2 + 1
    score = {"player": 0, "computer": 0}
    round_num = 1
    while score["player"] < needed and score["computer"] < needed:
        print(f"--- Round {round_num} ---")
        res = play_round()
        if res in ("player", "computer"):
            score[res] += 1
        print(f"Score -> You: {score['player']}  Computer: {score['computer']}\n")
        round_num += 1

    if score["player"] > score["computer"]:
        print("🎉 You won the match! 🎉")
    else:
        print("💻 Computer won the match. Better luck next time!")
    return score

def main():
    print("Welcome to Rock, Paper, Scissors!")
    while True:
        mode = input("Play single round (s) or best of N (b)? (q to quit): ").strip().lower()
        if mode == "q":
            print("Goodbye!")
            break
        if mode in ("s", "single"):
            play_round()
        elif mode in ("b", "best", "best of"):
            while True:
                n_str = input("Enter odd number of rounds (e.g. 3, 5, 7): ").strip()
                if n_str.isdigit():
                    n = int(n_str)
                    if n % 2 == 1 and n > 0:
                        play_best_of(n)
                        break
                print("Please enter a positive odd integer.")
        else:
            print("Unknown option. Type 's' or 'b' or 'q'.")

        again = input("Play again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing — bye!")
            break

if __name__ == "__main__":
    main()

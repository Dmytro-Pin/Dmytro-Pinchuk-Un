import random


CHOICES = ["rock", "scissor", "paper"]
BEATS = {
    "rock": "scissor",
    "scissor": "paper",
    "paper": "rock",
}


def determine_winner(player: str, computer: str) -> str:
    if player == computer:
        return "Нічия!"
    if BEATS[player] == computer:
        return "Ви перемогли!"
    return "Переміг комп'ютер!"


user_choice = input('Виберіть один варіант ["rock", "scissor", "paper"]: ').strip().lower()
if user_choice not in CHOICES:
    print("Помилка: потрібно ввести 'rock', 'scissor' або 'paper'.")
else:
    computer_choice = random.choice(CHOICES)
    print(f"Вибір комп'ютера: {computer_choice}")
    print(determine_winner(user_choice, computer_choice))
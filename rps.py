"""Rock Paper Scissors CLI with reusable and testable game logic."""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Final

VALID_CHOICES: Final[set[str]] = {"R", "P", "S"}
CHOICE_NAMES: Final[dict[str, str]] = {"R": "Rock", "P": "Paper", "S": "Scissors"}
WINNING_MATCHUPS: Final[set[tuple[str, str]]] = {("R", "S"), ("S", "P"), ("P", "R")}


@dataclass(frozen=True)
class RoundResult:
    player_choice: str
    opponent_choice: str
    winner: str  # tie | player | opponent


def normalize_choice(choice: str) -> str | None:
    """Normalize user input to R, P or S. Returns None for invalid values."""
    normalized = choice.strip().upper()
    return normalized if normalized in VALID_CHOICES else None


def determine_winner(player_choice: str, opponent_choice: str) -> str:
    """Return round winner: tie, player or opponent."""
    if player_choice == opponent_choice:
        return "tie"
    if (player_choice, opponent_choice) in WINNING_MATCHUPS:
        return "player"
    return "opponent"


def play_round(player_choice: str, opponent_choice: str | None = None) -> RoundResult:
    """Run one round and return structured result.

    If `opponent_choice` is not provided, a random one is generated.
    """
    normalized_player = normalize_choice(player_choice)
    if normalized_player is None:
        raise ValueError("Invalid player choice. Use only R, P or S.")

    cpu_choice = opponent_choice or random.choice(sorted(VALID_CHOICES))
    normalized_cpu = normalize_choice(cpu_choice)
    if normalized_cpu is None:
        raise ValueError("Invalid opponent choice. Use only R, P or S.")

    return RoundResult(
        player_choice=normalized_player,
        opponent_choice=normalized_cpu,
        winner=determine_winner(normalized_player, normalized_cpu),
    )


def ask_play_again(input_fn=input, print_fn=print) -> bool:
    """Ask user if they want to continue. Supports injection for tests."""
    while True:
        answer = input_fn("Would you like to play again? (Yes or No) ").strip().lower()
        if answer == "yes":
            return True
        if answer == "no":
            print_fn("Thank you for playing!")
            return False
        print_fn("Please answer with Yes or No.")


def format_round_message(result: RoundResult) -> str:
    """Format user-facing text describing round outcome."""
    base = (
        f"You chose: {CHOICE_NAMES[result.player_choice]}\n"
        f"I chose: {CHOICE_NAMES[result.opponent_choice]}\n"
    )
    if result.winner == "tie":
        return base + "Tie!"
    if result.winner == "player":
        return base + "You win!"
    return base + "I win!"


def play_rps() -> None:
    """CLI game loop."""
    play = True
    while play:
        print("\nRock Paper Scissors - GO!")
        user_input = input("What's your choice? [R]ock, [P]aper or [S]cissors? ")

        if normalize_choice(user_input) is None:
            print("Please choose only one valid letter: R, P, or S.")
            continue

        result = play_round(user_input)
        print(format_round_message(result))
        play = ask_play_again()


if __name__ == "__main__":
    play_rps()

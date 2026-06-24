"""

File: team_wins.py
Description: This program reads a sports game data file, counts wins and losses
             for a specified team, and displays the results.
Assignment Number: 8
Name: <ABIWU MICHAEL KOFI>
SID:  <2425402790>
Email: <abiwuamk17@gmail.com>
Grader: <AUGUSTUS BUCKMAN>
On my honor, <ABIWU MICHAEL KOFI>, this programming assignment is my own work
and I have not provided this code to any other student.
"""
import os


def get_file_name():
    """
    Prompts the user for a file name and returns it as a string.
    """
    return input("Enter file name: ")


def get_team_name():
    """
    Prompts the user for a team name and returns it as a string.
    """
    return input("Enter team name: ")


def process_game(in_file, team):
    """
    Reads one game (5 lines) from the file, determines if the specified team
    won or lost, and returns (win_count, loss_count) for that game.
    """
    date = in_file.readline().strip()
    away_team = in_file.readline().strip()
    away_score = int(in_file.readline().strip())
    home_team = in_file.readline().strip()
    home_score = int(in_file.readline().strip())

    wins = 0
    losses = 0

    if team == away_team:
        if away_score > home_score:
            wins = 1
        else:
            losses = 1
    elif team == home_team:
        if home_score > away_score:
            wins = 1
        else:
            losses = 1

    return wins, losses


def main():
    """
    Main function: gets file name and team name from user, opens the file,
    counts wins and losses, and displays results.
    """
    filename = get_file_name()

    if not os.path.isfile(filename):
        print("File not found.")
        return

    team = get_team_name()

    in_file = open(filename, 'r')

    num_games = int(in_file.readline().strip())
    total_wins = 0
    total_losses = 0

    for i in range(num_games):
        game_wins, game_losses = process_game(in_file, team)
        total_wins += game_wins
        total_losses += game_losses

    in_file.close()

    print("Number of games won:", total_wins)
    print("Number of games lost:", total_losses)


if __name__ == "__main__":
    main()

# This is a sample Python script.
# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

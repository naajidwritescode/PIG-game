# Allow the user to choose how many players will play
# Allow the user to roll dice ---> random number generator
# If dice = 1, cancel their turn, move onto next player
# If dice is greater than 1, store this and give the user the option to roll again
# If the player gets more than 1 when rolling again, add it to their score for the turn
# If the player rolls 1 , cancel their turn and only 0 gets added to their total score
# Let each  player in turn play
# First to hit 30 wins


# Store their scores in a dictionary


import random

WINNING_SCORE = 30


def roll_dice():
    while True:
        rolling = input("Press 'x' to roll the dice: ").lower().strip()

        if rolling != 'x':
            print("Wrong Input!")
        else:
            break

    random_number = random.randint(1, 6)

    print(f"\nYou rolled {random_number}")

    return random_number


def ask_num_players():
    while True:
        players = input("\nEnter the number of players that will play (1-4): ")

        try:
            players = int(players)
            if 1 <= players <= 4:
                return players
            else:
                print("Enter a number between 1-4")
                continue
        except ValueError:
            print("Please enter a number")


def main():

    num_of_players = ask_num_players()

    players = [player + 1 for player in range(num_of_players)]
    print(f"\n{num_of_players} player are playing this game\n")

    score = {player: 0 for player in players}

    while True:
        for player in players:
            print(f"\nIt's player {player}'s turn")
            temp_score = 0

            while True:

                dice_number = roll_dice()
                if dice_number == 1:
                    temp_score = 0
                    print("\nUnlucky! Turn Cancelled.")
                    break

                else:
                    temp_score += dice_number

                more_roll = input(
                    "\nWant to roll again? (y/n): ").strip().lower()

                if more_roll != 'y':
                    break
            score[player] += temp_score
            print(f"Player {player}'s score is {score[player]}")
            if score[player] >= WINNING_SCORE:
                print("\nGame Over")
                print(f"\nPLAYER {player} WINS WITH {score[player]} POINTS\n")
                return


main()

'''
    # Player 1 roll dice
    roll_dice()  # Retuurns their dice number
    # roll_dice() gives 0 --> cancel turn

    # Ask if they want to roll again
'''

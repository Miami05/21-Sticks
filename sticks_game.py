TOTAL_STICKS = 21


def get_move(player, sticks_left):
    """
    Keep asking Player {player} until they enter a valid integer in [1..min(3, sticks_left)].
    """
    limit = min(3, sticks_left)
    while True:
        try:
            moves = int(input(f"Player {player} takes: "))
        except ValueError:
            print("You need to input a number")
            continue
        if 1 <= moves <= limit:
            return moves
        print(f"Please enter a number from 1 to {limit}")


def bot_first_move(sticks_left):
    move = sticks_left % 4
    return 1 if move == 0 else move


def bot_folloup_move(human_move, sticks_left):
    target = 4 - human_move
    return target if target <= sticks_left else sticks_left


def main():
    print("21 sticks in the pile")
    sticks = TOTAL_STICKS
    bot_move = bot_first_move(sticks)
    print(f"Bot takes: {bot_move} sticks")
    sticks -= bot_move
    print(f"{sticks} stick in the pile.")
    if sticks == 0:
        print("Bot won!")
        return
    player = 1
    while sticks > 0:
        move = get_move(player, sticks)
        print(f"Player 1 takes: {move} sticks")
        sticks -= move
        print(f"{sticks} sticks in the pile.")
        if sticks == 0:
            print(f"Player {player} won!")
            break
        bot_move = bot_folloup_move(move, sticks)
        print(f"Bot takes: {bot_move}")
        sticks -= bot_move
        print(f"{sticks} stick in the pile.")
        if sticks == 0:
            print("Bot won!")
            break


if __name__ == "__main__":
    main()

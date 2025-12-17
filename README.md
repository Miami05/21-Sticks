
# 21 Sticks Game

A command-line implementation of the classic "21 Sticks" strategy game. Play against an AI bot that uses optimal game theory to create a challenging opponent.

## Rules

- Start with 21 sticks in a pile
- Players alternate taking 1, 2, or 3 sticks per turn
- The player who takes the last stick wins
- Bot moves first

## Installation & Usage

```bash
python sticks_game.py
```

**Requirements:** Python 3.6+

## Example Game

21 sticks in the pile  
Bot takes: 1 sticks  
20 stick in the pile.  
Player 1 takes: 3  
Player 1 takes: 3 sticks  
17 sticks in the pile.  
Bot takes: 1  
16 stick in the pile.  
Player 1 takes: 2  
Player 1 takes: 2 sticks  
14 sticks in the pile.  
...  
Player 1 won!


## How to Win

The bot uses a mathematical strategy based on multiples of 4:
- **Bot's first move:** Takes enough to leave 20 sticks (divisible by 4)
- **Bot's strategy:** Whatever you take, the bot responds to make the total = 4

**To beat the bot:** You need to break this pattern. If you can force the bot into a position where it can't maintain multiples of 4, you can win!

## Game Theory

**Winning positions** (good for the player whose turn it is):
- Any number NOT divisible by 4: 1, 2, 3, 5, 6, 7, 9, 10, 11, 13...

**Losing positions** (bad for the player whose turn it is):
- Numbers divisible by 4: 4, 8, 12, 16, 20

Since the game starts at 21 (21 % 4 = 1), the bot takes 1 stick to leave you with 20—a losing position. With perfect play, the bot will always win from 21 sticks.

## Customization

Change the starting number of sticks:

TOTAL_STICKS = 25 # Try different values

**Note:** The bot is optimized for numbers where `TOTAL_STICKS % 4 != 0`.

## Functions

- `get_move(player, sticks_left)` - Get and validate player input
- `bot_first_move(sticks_left)` - Calculate optimal opening move
- `bot_folloup_move(human_move, sticks_left)` - Respond to maintain winning position
- `main()` - Game loop

## License

MIT License - Copyright (c) 2025

---

**Challenge:** Can you figure out a starting number of sticks where YOU have the winning advantage? 🎲


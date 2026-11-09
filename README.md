# 91

A small beginner exercise: a number guessing game in one Python script. The computer picks a random integer from 1 to 99 and the player types guesses until they hit it, getting "guess is low" or "guess is high" hints along the way.

## Requirements

- Python 3 (standard library only)

## Setup

No installation needed; clone or download the file.

## Usage

```bash
python numbergenerator.py
```

The script first prints the secret number (a leftover debugging line), then prompts `Enter an integer from 1 to 99:` repeatedly, printing `guess is low` or `guess is high` after each wrong guess and `you guessed it!` when you match it. Entering something that is not an integer raises a `ValueError` and ends the program.

## How it works

`random.randint(1, 99)` picks the target. The `while` condition `n != "guess"` compares the integer to the literal string `"guess"`, so it is always true; the loop actually ends via the `break` in the `else` branch when the guess equals the target. The bare `print` statements are Python 2 leftovers and do nothing in Python 3.

## Project layout

- `numbergenerator.py`: the whole game.

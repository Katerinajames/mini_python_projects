# mini_python_projects
Mini projects for beginners 
#https://realpython.com/python-dice-roll/
**pig_latin** 

Pig latin is a simple linguistic game.If a user enters a word that begins with a vowel ,the word way is added at the end of it.
If a user enters a word that begins with a consonant,the first consonant is moved at the end of the word and the word ay is added 



**circumference_circle_calculation.py**

# Circle Circumference Calculator

A simple Python program that calculates the circumference of a circle.

## Formula

C = 2 * π * r

Where:
- `C` = Circumference
- `π` = Pi (3.14159...)
- `r` = Radius of the circle

## Features

- Asks the user for the radius
- Does not accept negative numbers or zero
- Handles invalid input (e.g. text instead of a number)
- Shows the result with 2 decimal places

**dark_outside.py**

  This is a simple Python program which prompts users to answer if it is dark outside.
 ## How it works

The program asks:
> Is it dark outside? (y/n):

- If the user answers `y`, `yes`, `yeah`, or `yep`, it prints:
  `ZZZZZZ 😴 good night`
- Otherwise, it prints:
  `Okay, still party time! 🎉`


# pig_latin.py

A simple Python program that translates English words into Pig Latin.

## How it works

The program asks the user to type a word, then translates it using these rules:

1. **If the word starts with a vowel** (a, e, i, o, u, y):
   Add `way` to the end.
   - `apple` -> `appleway`

2. **If the word starts with a consonant:**
   Move all the letters before the first vowel to the end, then add `ay`.
   - `hello` -> `ellohay`
   - `school` -> `oolschay`

3. **If the word has no vowels:**
   Add `ay` to the end.

## Features

- Keeps asking for new words until you stop
- Does not accept an empty word
- Works with uppercase and lowercase letters
- Press `Enter` to try again, type `n` to stop

## How to run

```bash
python pig_latin.py


**dice_rolling_simulator.py**

This is a roll dice simulation implemented with Python.

## How it works

The program simulates rolling two 6-sided dice.

- Press `Enter` to roll the dice
- Type `q` to quit the game
- Any other input shows `Invalid input`

The game allows a maximum of 7 rolls.

## Features

- Rolls two dice with random numbers from 1 to 6
- Shows the result of each roll
- Counts the total number of rolls
- Lets the user quit early with `q`

## How to run

```bash
python dice_rolling_simulator.py

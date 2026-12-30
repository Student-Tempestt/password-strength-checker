# Password Strength Checker

A Python program that checks how strong a password is and gives tips to make it stronger. The password is typed hidden and is never saved, logged, or sent anywhere.

## What it checks
- At least 12 characters
- Uppercase and lowercase letters
- A number
- A symbol
- Whether it is on a common-password list

## How to run
python password_checker.py

## Example
Strength: Weak (2/5)
- Use at least 12 characters.
- Add a symbol like !, @, or #.

## What I learned
- Using getpass to hide password input
- Scoring with if/else and storing tips in a list
- Reading a common-password list from a separate file
- Handling a missing file without crashing

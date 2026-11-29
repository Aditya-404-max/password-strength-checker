# Password Strength Checker

A beginner-friendly Python project that checks how strong a password is and suggests how to improve it.

## Features

- Checks minimum length (8 characters)
- Checks for capital letters, small letters, numbers and special characters
- Blocks very common passwords like `password` and `123456`
- Gives a score out of 5 and a strength label (Weak / Medium / Strong)
- Shows suggestions to make a weak password stronger

## Requirements

- Python 3.6 or higher
- No extra libraries needed

## How to run

1. Clone this repository or download `password_checker.py`.
2. Open a terminal in the project folder.
3. Run:

```bash
python password_checker.py
```

## Example

```
Enter your password: abc
Score: 1/5
Strength: Weak

Suggestions to improve:
- Password must be at least 8 characters long
- Add at least one capital letter (A-Z)
- Add at least one number (0-9)
- Add at least one special character (!@#$...)
```

```
Enter your password: Str0ng!Pass
Score: 5/5
Strength: Strong

Great! Your password is strong.
```

## What I learned

- Taking user input with `input()`
- Using `if / elif / else` for decisions
- Working with strings (`isupper`, `islower`, `isdigit`)
- Writing small reusable functions

## Future improvements

- Hide password input using the `getpass` module
- Add a graphical interface (GUI)
- Check password strength with a larger list of common passwords

## License

This project is open source under the MIT License.

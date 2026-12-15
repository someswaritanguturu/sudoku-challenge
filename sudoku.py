
import random

print("=" * 40)
print("         SUDOKU CHALLENGE")
print("=" * 40)

board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

solution = [
    [5,3,4,6,7,8,9,1,2],
    [6,7,2,1,9,5,3,4,8],
    [1,9,8,3,4,2,5,6,7],
    [8,5,9,7,6,1,4,2,3],
    [4,2,6,8,5,3,7,9,1],
    [7,1,3,9,2,4,8,5,6],
    [9,6,1,5,3,7,2,8,4],
    [2,8,7,4,1,9,6,3,5],
    [3,4,5,2,8,6,1,7,9]
]

original = [row[:] for row in board]

def display_board():
    print("\n")
    for row in board:
        print(" ".join(str(n) if n != 0 else "_" for n in row))

mistakes = 0

while True:

    display_board()

    print("\nEnter row and column (1-9)")
    print("Enter 0 to quit")

    try:
        row = int(input("Row: "))
        if row == 0:
            break

        col = int(input("Column: "))
        if col == 0:
            break

        num = int(input("Number (1-9): "))

        if not (1 <= row <= 9 and 1 <= col <= 9
                and 1 <= num <= 9):
            print("Invalid input!")
            continue

        row -= 1
        col -= 1

        if original[row][col] != 0:
            print("You cannot change a fixed number!")
            continue

        if num == solution[row][col]:
            board[row][col] = num
            print("Correct! Great job!")
        else:
            mistakes += 1
            print("Wrong number! Try again.")
            print("Mistakes:", mistakes)

        if board == solution:
            display_board()
            print("\nCONGRATULATIONS! YOU SOLVED SUDOKU!")
            print("Total mistakes:", mistakes)
            break

    except ValueError:
        print("Please enter valid numbers!")

print("\nThanks for playing!")

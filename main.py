import random

MAX_LINE = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}


symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines


def get_solt_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for i in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for col in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for row in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns


def print_solt_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], "|", end="")
            else:
                print(column[row])


def deposit():
    while True:
        amount = input("what would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than zero")
        else:
            print("please enter a number")
    return amount


def get_number_of_lines():
    while True:
        line = input("how many line to bet on (1-" + str(MAX_LINE) + ")? ")
        if line.isdigit():
            line = int(line)
            if 1 <= line <= 3:
                break
            else:
                print("Enter a valid numer of line. ")
        else:
            print("Please enter a number")
    return line


def get_bet():
    while True:
        amount = input("What do you like to bet ? ")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between. {MIN_BET} - {MAX_BET}")
        else:
            print("Please enter a number")
    return amount


def spin(balance):
    lines = get_number_of_lines()

    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print("you dont have enough amount put a bet")
        else:
            break

    print(f"Balance and Lines {balance} {lines}")

    slots = get_solt_machine_spin(ROWS, COLS, symbol_count)
    print_solt_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"You Won ${winnings} . ")
    print(f"You Won line ", *winning_lines)
    return winnings - total_bet


def main():
    balance = deposit()
    while True:
        print(f"Curent balance is ${balance}")
        anwser = input("Press enter to spin (q to quit)")
        if anwser == "q":
            break
        balance += spin(balance)



main()

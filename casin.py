#есле что можно писать и маленький y или n когда снова хочешь крутануть
import random

def spin_row():
    symbols = ['🍋', '🍒', '🍉','🍆']

    return[random.choice(symbols) for _ in range(3)]

def print_row(row):
    print("-------------")
    print(" | ".join(row))
    print("-------------")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍋':
            return bet * 6.6
        elif row[0] == '🍒':
            return bet * 6.6 
        elif row[0] == '🍉':
            return bet * 5.6
        elif row[0] == '🍆':
            return bet * 7
        
    return 0 

def main():
    balance = 10000

    print("------------------")
    print("Welcome to PYslots")
    print("Symbols:🍋 🍒 🍉 🍆")
    print("------------------")

    while balance > 0:
        print(f"Current balance: ${balance}")
        bet = input("Place your bet amount:")

        if not bet.isdigit():
            print("Plese enter a valid number")
            continue
        bet = int(bet)
        
        if bet > balance:
            print("Not enough")
            continue

        if bet <= 0:
            print("That must be greater than zero")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning...")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won ${payout}")
            print("-------------")
        else:
            print("Sorry you lost")
            print("-------------")

        balance += payout

        play_again = input("Do you want to spin again? (Y/N)").upper()
    
        if play_again != 'Y':
            break
    print("------------------------------------------------------")
    print(f"Your balance is ${balance}, plese top up your account.")
    print("------------------------------------------------------")




if __name__ == '__main__':

    main()

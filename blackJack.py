import random
from tkinter import *
from tkinter import messagebox
import os
import sys

# -----------------------------
# Card setup
# -----------------------------
cards = [("Ace", 11), ("Two", 2), ("Three", 3), ("Four", 4),
         ("Five", 5), ("Six", 6), ("Seven", 7), ("Eight", 8),
         ("Nine", 9), ("Ten", 10), ("Jack", 10), ("Queen", 10), ("King", 10)]
suits = ["hearts", "spades", "diamonds", "clubs"]

# -----------------------------
# Game state
# -----------------------------
player_cards = []
player_labels = []
dealer_cards = []
dealer_labels = []
player_value = 0
dealer_value = 0
account_value = 500
bet_value = 0

# -----------------------------
# Window setup
# -----------------------------
window = Tk()
window.title("Blackjack")
window.configure(bg='#35654D')

# Frames for layout
frame_dealer = Frame(window, bg='#35654D')
frame_dealer.grid(row=0, column=0, columnspan=3, pady=10)

frame_player = Frame(window, bg='#35654D')
frame_player.grid(row=1, column=0, columnspan=3, pady=10)

frame_controls = Frame(window, bg='#35654D')
frame_controls.grid(row=2, column=0, columnspan=3, pady=10)

frame_bets = Frame(window, bg='#35654D')
frame_bets.grid(row=3, column=0, columnspan=3, pady=10)

# -----------------------------
# Labels
# -----------------------------
account_label = Label(window, text=f"Account: ${account_value}", font=("Arial", 15), bg='#35654D')
account_label.grid(row=4, column=0, columnspan=3)

bet_label = Label(window, text=f"Bet: ${bet_value}", font=("Arial", 15), bg='#35654D')
bet_label.grid(row=5, column=0, columnspan=3)

make_a_bet_label = Label(frame_bets, text="Place a bet:", font=("Arial", 15), bg='#35654D')
make_a_bet_label.grid(row=0, column=0, columnspan=3, pady=5)

# -----------------------------
# Helper function for file path
# -----------------------------
def resource_path(filename):
    """Return the path to resource (works for .py and PyInstaller .exe)"""
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(__file__)
    return os.path.join(base_path, filename)

# -----------------------------
# Hand value calculation (Ace corrected)
# -----------------------------
def calculate_hand_value(hand_cards):
    total = sum(card[1] for card in hand_cards)
    aces = sum(1 for card in hand_cards if card[0] == "Ace")
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

# -----------------------------
# Deal a single card
# -----------------------------
def deal(hand_cards, hand_labels, frame):
    card = random.choice(cards)
    suit = random.choice(suits)

    file_path = resource_path(os.path.join("Cards", f"{card[0]}_of_{suit}.png"))
    card_image = PhotoImage(file=file_path)

    label = Label(frame, text=f"{card[0]} of {suit}", font=('Arial', 15, 'bold'),
                  fg='black', bg='#35654D', padx=10, pady=10,
                  image=card_image, compound='bottom')
    label.image = card_image
    label.grid(row=0, column=len(hand_labels))

    hand_cards.append(card)
    hand_labels.append(label)
    return card[1]

# -----------------------------
# Game logic
# -----------------------------
def new_game():
    global player_cards, dealer_cards, player_labels, dealer_labels
    global player_value, dealer_value

    # Clear previous cards
    for label in player_labels + dealer_labels:
        label.destroy()
    player_cards, dealer_cards = [], []
    player_labels, dealer_labels = [], []
    player_value = 0
    dealer_value = 0

    # Deal initial dealer card
    dealer_value += deal(dealer_cards, dealer_labels, frame_dealer)

def place_bet(amount):
    global bet_value, account_value
    if account_value <= 0:
        messagebox.showinfo("Game Over", "No more money left!")
        window.destroy()
    else:
        bet_value = amount
        bet_label.config(text=f"Bet: ${bet_value}")
        player_deal()

def player_deal():
    global player_value
    deal(player_cards, player_labels, frame_player)
    deal(player_cards, player_labels, frame_player)
    player_value = calculate_hand_value(player_cards)

def hit():
    global player_value, bet_value
    if bet_value == 0:
        messagebox.showinfo("Place a Bet", "Place a bet first!")
        return

    deal(player_cards, player_labels, frame_player)
    player_value = calculate_hand_value(player_cards)

    if player_value > 21:
        messagebox.showinfo("Game Over", "Player busts! Dealer wins!")
        lost()
        new_game()

def stand():
    global dealer_value, player_value, bet_value
    if bet_value == 0:
        messagebox.showinfo("Place a Bet", "Place a bet first!")
        return

    while dealer_value < 17:
        deal(dealer_cards, dealer_labels, frame_dealer)
        dealer_value = calculate_hand_value(dealer_cards)

    # Determine winner
    if dealer_value > 21 or player_value > dealer_value:
        messagebox.showinfo("Game Over", "You win!")
        win()
    elif dealer_value > player_value:
        messagebox.showinfo("Game Over", "Dealer wins!")
        lost()
    else:
        messagebox.showinfo("Game Over", "It's a tie!")

    new_game()

def lost():
    global account_value, bet_value
    account_value -= bet_value
    account_label.config(text=f"Account: ${account_value}")
    bet_value = 0
    bet_label.config(text=f"Bet: ${bet_value}")

def win():
    global account_value, bet_value
    account_value += bet_value
    account_label.config(text=f"Account: ${account_value}")
    bet_value = 0
    bet_label.config(text=f"Bet: ${bet_value}")

# -----------------------------
# Buttons
# -----------------------------
Button(frame_controls, text="HIT", command=hit, font=("Arial", 15), fg="black", bg="red").grid(row=0, column=0, padx=10)
Button(frame_controls, text="STAND", command=stand, font=("Arial", 15), fg="black", bg="blue").grid(row=0, column=1, padx=10)

Button(frame_bets, text="$20", command=lambda: place_bet(20), font=("Arial", 15), fg="black", bg="green").grid(row=1, column=0, padx=5)
Button(frame_bets, text="$30", command=lambda: place_bet(30), font=("Arial", 15), fg="black", bg="green").grid(row=1, column=1, padx=5)
Button(frame_bets, text="$50", command=lambda: place_bet(50), font=("Arial", 15), fg="black", bg="green").grid(row=1, column=2, padx=5)

# -----------------------------
# Start game
# -----------------------------
new_game()
window.mainloop()

import random

card_values = { 
    '2 ♠': 2, '3 ♠': 3, '4 ♠': 4, '5 ♠': 5,
    '6 ♠': 6, '7 ♠': 7, '8 ♠': 8, '9 ♠': 9,
    '10 ♠': 10, 'J ♠': 10, 'Q ♠': 10, 'K ♠': 10, 'A ♠': 11,

    '2 ♥': 2, '3 ♥': 3, '4 ♥': 4, '5 ♥': 5,
    '6 ♥': 6, '7 ♥': 7, '8 ♥': 8, '9 ♥': 9,
    '10 ♥': 10, 'J ♥': 10, 'Q ♥': 10, 'K ♥': 10, 'A ♥': 11,

    '2 ♦': 2, '3 ♦': 3, '4 ♦': 4, '5 ♦': 5,
    '6 ♦': 6, '7 ♦': 7, '8 ♦': 8, '9 ♦': 9,
    '10 ♦' : 10, 'J ♦': 10, 'Q ♦': 10, 'K ♦': 10, 'A ♦': 11,

    '2 ♣': 2, '3 ♣': 3, '4 ♣': 4, '5 ♣': 5,
    '6 ♣': 6, '7 ♣': 7, '8 ♣': 8, '9 ♣': 9,
    '10 ♣': 10, 'J ♣': 10, 'Q ♣': 10, 'K ♣': 10, 'A ♣': 11
    }  
deck = list(card_values.keys())# Create a standard deck of cards
random.shuffle(deck)  # Shuffle the deck

player_hand = []
dealer_hand = []
player_score = 0
dealer_score = dealer_score = 0

def deal_card(hand):
    global deck
    for i in range(2):  # Deal two cards to each player
        if len(deck) == 0:
            print("")
            print("Deck is empty, reshuffling...")
            deck = list(card_values.keys())
            random.shuffle(deck)
        hand.append(deck.pop())

def deal_1_card(hand):
    global deck
    if len(deck) == 0:
        print("")
        print("Deck is empty, reshuffling...")
        deck = list(card_values.keys())
        random.shuffle(deck)
    hand.append(deck.pop())

def calculate_score(hand):
    score = 0
    ace_count = 0
    for card in hand:
        score += card_values[card]
        if card == 'A':
            ace_count += 1
    while score > 21 and ace_count > 0:
        score -= 10
        ace_count -= 1
    return score


def player_turn():
    global player_score
    while True:
        player_score = calculate_score(player_hand)
        display_hands()
        if player_score > 21:
            print("")
            print("Player busts! Dealer wins.")
            print("")
            return False
        print("")
        action = input("Do you want to (H)it or (S)tand?  ").strip().upper()
        print("")
        if action == 'H':
            deal_1_card(player_hand)
        elif action == 'S':
            break
        else:
            print("")
            print("Invalid input, please enter 'H' or 'S'.")
    return True 

def dealer_turn():
    global dealer_score
    while dealer_score < 17:
        deal_1_card(dealer_hand)
        dealer_score = calculate_score(dealer_hand)
        input("Dealer hits. Press Enter to continue...")
        print("")
    display_hands()
    if dealer_score > 21:
        print("")
        print("Dealer busts! Player wins.")
        print("")
        return False
    return True

def display_hands():
    print(f"Player's hand: {player_hand} (Score: {player_score})")
    print("")
    if input == 'S':
        print(f"Dealer's hand: {dealer_hand} (Score: {dealer_score})")
        print("Hello")
    else:
        print(f"Dealer's hand: {dealer_hand[0], '?'} (Score: {dealer_score})")
    print("---------------------")


def main():
    print("")
    print("Welcome To Blackjack!")
    print("---------------------")
    start_game = input("Do you want to start a new game (Y) or (N)?  ").strip().upper()
    if start_game != 'Y':
        return
    deal_card(player_hand)
    print("---------------------")
    deal_card(dealer_hand)
    
    if not player_turn():
        return
    
    if not dealer_turn():
        return
    
    if player_score == 21:
        print("")
        print("Blackjack! Player wins!")
    elif dealer_score == 21:
        print("")
        print("Blackjack! Dealer wins!")
    elif player_score > dealer_score:
        print("Player wins!")
    elif player_score < dealer_score:
        print("Dealer wins!")
    else:
        print("It's a tie!")    

""""
    while True:
        print("---------------------")
        play_again = input("Do you want to play again (Y) or (N)?  ").strip().upper()
        if play_again != 'Y':
            break
        else:
            player_hand.clear()
            dealer_hand.clear()
            player_score = 0
            dealer_score = 0
            deal_card(player_hand)
            deal_card(dealer_hand)
            return
"""


main()



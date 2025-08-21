import random

class CardDeck:
    def __init__(self):
        self.card_values = {
            '2 ': 2, '3 ': 3, '4 ': 4, '5 ': 5,
            '6 ': 6, '7 ': 7, '8 ': 8, '9 ': 9,
            '10 ': 10, 'J ': 10, 'Q ': 10, 'K ': 10, 'A ': 11,

            '2 ': 2, '3 ': 3, '4 ': 4, '5 ': 5,
            '6 ': 6, '7 ': 7, '8 ': 8, '9 ': 9,
            '10 ': 10, 'J ': 10, 'Q ': 10, 'K ': 10, 'A ': 11,

            '2 ': 2, '3 ': 3, '4 ': 4, '5 ': 5,
            '6 ': 6, '7 ': 7, '8 ': 8, '9 ': 9,
            '10 ': 10, 'J ': 10, 'Q ': 10, 'K ': 10, 'A ': 11,

            '2 ': 2, '3 ': 3, '4 ': 4, '5 ': 5,
            '6 ': 6, '7 ': 7, '8 ': 8, '9 ': 9,
            '10 ': 10, 'J ': 10, 'Q ': 10, 'K ': 10, 'A ': 11
        }
        self.deck = list(self.card_values.keys())
        random.shuffle(self.deck)

    def deal_card(self):
        if len(self.deck) == 0:
            print("")
            print("Deck is empty, reshuffling...")
            self.deck = list(self.card_values.keys())
            random.shuffle(self.deck)
        return self.deck.pop()

    def calculate_score(self, hand):
        score = 0
        ace_count = 0
        for card in hand:
            score += self.card_values[card]
            if card == 'A ':
                ace_count += 1
        while score > 21 and ace_count > 0:
            score -= 10
            ace_count -= 1
        return score


class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.score = 0

    def draw(self, deck):
        self.hand.append(deck.deal_card())

    def calculate_score(self, deck):
        self.score = deck.calculate_score(self.hand)


class Dealer(Player):
    def __init__(self):
        super().__init__("Dealer")


class Game:
    def __init__(self):
        self.deck = CardDeck()
        self.player = Player("Player")
        self.dealer = Dealer()

    def display_hands(self):
        print(f"{self.player.name}'s hand: {self.player.hand} (Score: {self.player.score})")
        print("")
        if input == 'S':
            print(f"{self.dealer.name}'s hand: {self.dealer.hand} (Score: {self.dealer.score})")
        else:
            print(f"{self.dealer.name}'s hand: {[self.dealer.hand[0], '?']} (Score: {self.dealer.score})")
        print("---------------------")

    def player_turn(self):
        while True:
            self.player.calculate_score(self.deck)
            self.display_hands()
            if self.player.score > 21:
                print("")
                print("Player busts! Dealer wins.")
                print("")
                return False
            print("")
            action = input("Do you want to (H)it or (S)tand?  ").strip().upper()
            print("")
            if action == 'H':
                self.player.draw(self.deck)
            elif action == 'S':
                break
            else:
                print("")
                print("Invalid input, please enter 'H' or 'S'.")
        return True

    def dealer_turn(self):
        while self.dealer.score < 17:
            self.dealer.draw(self.deck)
            self.dealer.calculate_score(self.deck)
            input("Dealer hits. Press Enter to continue...")
            print("")
        self.display_hands()
        if self.dealer.score > 21:
            print("")
            print("Dealer busts! Player wins.")
            print("")
            return False
        return True

    def play(self):
        print("")
        print("Welcome To Blackjack!")
        print("---------------------")
        start_game = input("Do you want to start a new game (Y) or (N)?  ").strip().upper()
        if start_game != 'Y':
            return
        for _ in range(2):
            self.player.draw



game = Game()
game.play()

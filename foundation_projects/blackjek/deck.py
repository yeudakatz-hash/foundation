from random import shuffle


def create_cards():
    cards = []
    for j in range(4):
        for i in range(1, 14):
            cards.append(int(i))
    shuffle(cards)
    return cards


def div_card(cards):
    player_cards = cards[:2]
    computer_cards = cards[2:4]
    cards = cards[4:]
    return player_cards, computer_cards, cards
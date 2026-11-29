def sum_cards(p_cards):
    total = 0
    for card in p_cards:
        if card == 1:
            if sum(p_cards) < 13:
                total += 11
            else:
                total += 1
        elif card > 10:
            total += 10
        else:
            total += card
    return total


def add_card(player_cards, cards, player):
    new_card = cards.pop(0)
    if player == "Computer":
        print(f"Computer drew {new_card}")
    else:
        print(f"Your drew {new_card}")
    player_cards.append(new_card)
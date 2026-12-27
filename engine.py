import random

CARD_VALUES = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 10,
    "Q": 10,
    "K": 10,
    "A": 1,
}

CARDS_PER_DECK = 52

def hand_value(cards):
    total = 0
    soft = False

    for card in cards:
        value = CARD_VALUES[card]
        total += value

    if "A" in cards and total + 10 <= 21:
        total += 10
        soft = True

    return total, soft


def build_shoe(num_decks):
    shoe = list(CARD_VALUES) * 4 * num_decks
    random.shuffle(shoe)
    return shoe


def hit(shoe, hand):
    card = shoe.pop(-1)
    hand.append(card)
    return card


def dealer_play(shoe, hand, hit_soft_17=False):
    total, soft = hand_value(hand)
    while total < 17 or (total == 17 and hit_soft_17 and soft):
        hit(shoe, hand)
        total, soft = hand_value(hand)


def is_blackjack(hand):
    total, _ = hand_value(hand)
    return len(hand) == 2 and total == 21

def settle_winner(player_hand, dealer_hand):
    player_total, _ = hand_value(player_hand)
    dealer_total, _ = hand_value(dealer_hand)
    player_bj = is_blackjack(player_hand)
    dealer_bj = is_blackjack(dealer_hand)

    if player_bj and not dealer_bj: 
        return 1.5

    if player_bj and dealer_bj: 
        return 0
    
    if dealer_bj: 
        return -1

    if player_total > 21: 
        return -1

    if dealer_total > 21: 
        return 1

    if player_total > dealer_total: 
        return 1

    if dealer_total > player_total: 
        return -1

    return 0

def deal_cards(shoe):

    player_hand = []
    dealer_hand = []

    for _ in range(2):
        hit(shoe, player_hand)
        hit(shoe, dealer_hand)

    return player_hand, dealer_hand

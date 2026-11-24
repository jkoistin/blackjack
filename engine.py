
CARD_VALUES = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'J': 10,
    'Q': 10,
    'K': 10,
    'A': 1
}

def hand_value(cards):
    total = 0
    soft = False

    for card in cards:
        value = CARD_VALUES[card]
        total += value

    if 'A' in cards and total + 10 <= 21:
        total += 10
        soft = True
            
    return total, soft
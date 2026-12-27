from engine import hand_value, build_shoe, hit, dealer_play, is_blackjack, settle_winner, deal_cards, CARDS_PER_DECK

def result_message(result):
    if result == 1.5:
        return "Blackjack! Player wins!"
    elif result == 1:
        return "Player wins!"
    elif result == 0:
        return "Push"
    else:
        return "Dealer wins!"

def ask_play_again():
    while True:
        again = input("Play another round? (y/n) ").strip().lower()
        if again == 'y':
            return True
        elif again == 'n':
            return False
        else:
            print("You need to choose y or n to continue")

def play_round(shoe):
    player_hand, dealer_hand = deal_cards(shoe)
    total, _ = hand_value(player_hand)
    print(f"Player's hand: {player_hand} Total: {total}")
    print(f"Dealer's first card: {dealer_hand[0]}")

    if is_blackjack(player_hand) or is_blackjack(dealer_hand): 
        print(f"Dealer cards:  {dealer_hand}")
        result = settle_winner(player_hand, dealer_hand)
        print(result_message(result))
        return

    while total < 21:
        choice = input("Hit or stand? (h/s) ").strip().lower()
        if choice == 'h':
            hit(shoe, player_hand)
            total, _ = hand_value(player_hand)
            print(f"Player's hand: {player_hand} Total: {total}")
        elif choice == 's':
            break
        else:
            print("You need to choose h or s")

    if total <= 21:
        print(f"Dealer cards: {dealer_hand}")
        dealer_play(shoe, dealer_hand)
        dealer_total, _ = hand_value(dealer_hand)
        print(f"Dealer's hand: {dealer_hand} Total: {dealer_total}")

    result = settle_winner(player_hand, dealer_hand)
    print(result_message(result))

if __name__ == "__main__":
    num_decks = 6
    num_cards = num_decks * CARDS_PER_DECK
    cut_point_cards = num_cards * 0.25
    shoe = build_shoe(num_decks)
    while True:
        if len(shoe) < cut_point_cards:
            print("Reshuffling...")
            shoe = build_shoe(num_decks)
        play_round(shoe)
        if not ask_play_again():
            break


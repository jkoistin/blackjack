from engine import hand_value, build_shoe, hit, dealer_play, is_blackjack, settle_winner, deal_cards

#1. create the shoe (build_shoe())
#2. deal the cards (deal_cards())
#3. show the cards (hand_value())
#4. check for blackjack (is_blackjack())
#5. if not 21, ask the player to hit or stand with loop
#6. Loop:
    #if player stays:
    #if player hits:
    #if player has blackjack
#7. hit for dealer if not >= 17 and player didnt bust or get blackjack
#8. decide the winner

def play_round():
    shoe = build_shoe(6)
    player_hand, dealer_hand = deal_cards(shoe)
    total, _ = hand_value(player_hand)
    print(f"Player's hand: {player_hand} Total: {total}")
    print(f"Dealer's first card: {dealer_hand[0]}")

    if is_blackjack(player_hand) or is_blackjack(dealer_hand): 
        print(f"Dealer cards:  {dealer_hand}")
        result = settle_winner(player_hand, dealer_hand)
        if result == 1.5:
            print("Blackjack! You win.")
        elif result == 0:
            print("Push")
        elif result == -1:
            print("Dealer wins.")
        return
    
play_round()


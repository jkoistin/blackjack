from engine import hand_value, build_shoe, hit, dealer_play, is_blackjack, settle_winner, deal_cards

# hand_value function tests


def test_soft_17():
    total, soft = hand_value(["A", "6"])
    assert total == 17
    assert soft is True


def test_ace_drops_to_one_when_hand_would_bust():
    total, soft = hand_value(["A", "6", "10"])
    assert total == 17
    assert soft is False


def test_cards_sum_5():
    total, soft = hand_value(["2", "3"])
    assert total == 5
    assert soft is False


def test_cards_sum_20():
    total, soft = hand_value(["K", "Q"])
    assert total == 20
    assert soft is False


def test_cards_sum_22():
    total, soft = hand_value(["10", "5", "7"])
    assert total == 22
    assert soft is False


def test_soft_blackjack():
    total, soft = hand_value(["A", "K"])
    assert total == 21
    assert soft is True


def test_soft_12():
    total, soft = hand_value(["A", "A"])
    assert total == 12
    assert soft is True


def test_soft_two_aces():
    total, soft = hand_value(["A", "A", "9"])
    assert total == 21
    assert soft is True


# build_shoe function tests


def test_has_52_cards():
    shoe = build_shoe(1)
    assert len(shoe) == 52


def test_has_312_cards():
    shoe = build_shoe(6)
    assert len(shoe) == 312


def test_has_24_aces():
    shoe = build_shoe(6)
    assert shoe.count("A") == 24


def test_has_96_ten_value_cards():
    shoe = build_shoe(6)
    assert shoe.count("10") + shoe.count("J") + shoe.count("Q") + shoe.count("K") == 96


def test_has_48_face_cards():
    shoe = build_shoe(4)
    assert shoe.count("J") + shoe.count("Q") + shoe.count("K") == 48


# hit function tests


def test_hit_add_card():
    shoe = ["5", "K", "A"]
    hand = ["7"]
    hit(shoe, hand)
    assert len(hand) == 2


def test_shoe_removing_card():
    shoe = ["5", "K", "A"]
    hand = ["7"]
    hit(shoe, hand)
    assert len(shoe) == 2


def test_hit_draw_top_card_and_return_last():
    shoe = ["5", "K", "A"]
    hand = ["7"]
    card = hit(shoe, hand)
    assert card == "A"
    assert hand[-1] == "A"


# dealer_play function tests


def test_dealer_stands_on_hard_17():
    hand = ["10", "7"]
    shoe = ["9", "2"]
    dealer_play(shoe, hand)
    assert hand == ["10", "7"]
    assert shoe == ["9", "2"]


def test_dealer_hits_on_hard_15():
    hand = ["10", "5"]
    shoe = ["9", "2"]
    dealer_play(shoe, hand)
    assert hand == ["10", "5", "2"]
    assert shoe == ["9"]


def test_dealer_hits_on_hard_16():
    hand = ["10", "6"]
    shoe = ["K"]
    dealer_play(shoe, hand)
    assert hand == ["10", "6", "K"]
    assert shoe == []


def test_dealer_hits_on_hard_9():
    hand = ["5", "4"]
    shoe = ["K", "3", "2"]
    dealer_play(shoe, hand)
    assert hand == ["5", "4", "2", "3", "K"]
    assert shoe == []


def test_dealer_stands_on_soft_17_with_ace():
    hand = ["A", "6"]
    shoe = ["5"]
    dealer_play(shoe, hand)
    assert hand == ["A", "6"]
    assert shoe == ["5"]


def test_dealer_hits_on_soft_17_with_ace():
    hand = ["A", "6"]
    shoe = ["9", "7", "5"]
    dealer_play(shoe, hand, hit_soft_17=True)
    assert hand == ["A", "6", "5", "7"]
    assert shoe == ["9"]


def test_dealer_stands_on_hard_17_with_rule():
    hand = ["10", "7"]
    shoe = ["5"]
    dealer_play(shoe, hand, hit_soft_17=True)
    assert hand == ["10", "7"]
    assert shoe == ["5"]


# is_blackjack function tests


def test_is_blackjack_with_ace_and_king():
    assert is_blackjack(["A", "K"]) is True


def test_is_blackjack_with_ten_and_ace():
    assert is_blackjack(["10", "A"]) is True


def test_is_blackjack_with_sevens():
    assert is_blackjack(["7", "7", "7"]) is False


def test_is_blackjack_with_ace_and_fives():
    assert is_blackjack(["A", "5", "5"]) is False


def test_is_blackjack_with_king_and_queen():
    assert is_blackjack(["K", "Q"]) is False


def test_is_blackjack_with_aces():
    assert is_blackjack(["A", "A"]) is False


# settle_winner function tests


def test_both_blackjack():  
    player_hand = ["A", "K"]
    dealer_hand = ["A", "Q"]
    assert settle_winner(player_hand, dealer_hand) == 0


def test_player_blackjack():
    player_hand = ["A", "K"]
    dealer_hand = ["5", "Q", "6"]
    assert settle_winner(player_hand, dealer_hand) == 1.5


def test_dealer_blackjack():
    player_hand = ["10", "K"]
    dealer_hand = ["A", "K"]
    assert settle_winner(player_hand, dealer_hand) == -1


def test_player_busts():
    player_hand = ["6", "K", "6"]
    dealer_hand = ["K", "Q"]
    assert settle_winner(player_hand, dealer_hand) == -1


def test_both_busts():
    player_hand = ["6", "Q", "6"]
    dealer_hand = ["K", "Q", "5"]
    assert settle_winner(player_hand, dealer_hand) == -1


def test_dealer_busts():
    player_hand = ["6", "J"]
    dealer_hand = ["K", "5", "10"]
    assert settle_winner(player_hand, dealer_hand) == 1


def test_player_higher():
    player_hand = ["10", "K"]
    dealer_hand = ["K", "9"]
    assert settle_winner(player_hand, dealer_hand) == 1


def test_player_lower():
    player_hand = ["10", "5"]
    dealer_hand = ["K", "9"]
    assert settle_winner(player_hand, dealer_hand) == -1


def test_equal():
    player_hand = ["10", "K"]
    dealer_hand = ["Q", "J"]
    assert settle_winner(player_hand, dealer_hand) == 0

#deal_cards function test

def test_both_have_two_cards():
    shoe = ['9', '10', 'K', '7', 'A', '2']
    player_hand, dealer_hand = deal_cards(shoe)
    assert player_hand == ['2', '7']
    assert dealer_hand == ['A', 'K']
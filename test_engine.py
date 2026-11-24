from engine import hand_value

def test_soft_17():
    total, soft = hand_value(['A', '6'])
    assert total == 17
    assert soft is True

def test_ace_drops_to_one_when_hand_would_bust():
    total, soft = hand_value(['A', '6', '10'])
    assert total == 17
    assert soft is False

def test_cards_sum_5():
    total, soft = hand_value(['2', '3'])
    assert total == 5
    assert soft is False

def test_cards_sum_20():
    total, soft = hand_value(['K', 'Q'])
    assert total == 20
    assert soft is False

def test_cards_sum_22():
    total, soft = hand_value(['10', '5', '7'])
    assert total == 22
    assert soft is False

def test_soft_blackjack():
    total, soft = hand_value(['A', 'K'])
    assert total == 21
    assert soft is True

def test_soft_12():
    total, soft = hand_value(['A', 'A'])
    assert total == 12
    assert soft is True

def test_soft_two_aces():
    total, soft = hand_value(['A', 'A', '9'])
    assert total == 21
    assert soft is True
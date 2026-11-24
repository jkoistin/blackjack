from engine import hand_value

def test_soft_17():
    total, soft = hand_value(['A', '6'])
    assert total == 17
    assert soft is True

def test_ace_drops_to_one_when_hand_would_bust():
    total, soft = hand_value(['A', '6', '10'])
    assert total == 17
    assert soft is False
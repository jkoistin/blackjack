from engine import hand_value

def test_soft_17():
    total, soft = hand_value(['A', '6'])
    assert total == 17
    assert soft == True
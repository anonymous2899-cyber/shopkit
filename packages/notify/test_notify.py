from notify import order_message

def test_message_tidies_the_name():
    assert order_message(" sam lee ", 42) == "Hi Sam Lee, order #42 is on its way !"

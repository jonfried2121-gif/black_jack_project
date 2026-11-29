from game_helper.utils import *

def black_jack():
    cards = create_dec()
    cards = shuffle(cards)
    player_dec = hand_2_cards(cards)
    computer_dec = hand_2_cards(cards)
    if not player_turn(player_dec,cards):
        result_printer(player_dec,computer_dec)
        return
    if not computer_turn(computer_dec,cards):
        result_printer(player_dec,computer_dec)
        return
    result_printer(player_dec,computer_dec)

black_jack()


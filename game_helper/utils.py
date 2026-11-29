
import random
from game_helper.printer import user_input,hand_printer,result_printer
from game_helper.calculator import get_score,get_total

def create_dec():
    cards = []
    for j in range(4):
        for i in range(2,15):
            if i  == 11:
                cards.append({"j":10})
            elif i == 12:
                cards.append({"q":10})
            elif i == 13:
                cards.append({"k":10})
            elif i == 14:
                cards.append({"a":[1,11]})
            else:
                cards.append({str(i):i})
    return cards


def shuffle(cards:list):
    for i in range(1000):
        index1 = random.randint(0,len(cards)-1)
        card = cards.pop(index1)
        index2 = random.randint(0,len(cards)-1)
        cards.insert(index2,card)
    return cards

def hand_2_cards(cards:list):
    hand = []
    hand.append(cards.pop())
    hand.append(cards.pop())
    return hand


def player_turn(player:list[dict],cards:list[dict]):
    flag = True
    while get_total(player) < 21 and flag:
        hand_printer(player,"player")
        user_res = user_input()
        if user_res == "y":
            card = list(drew(player,cards))[0]
            print(f"you drew {card}")
        else:
            flag = False
    if get_total(player) > 21:
        return
    else:
        return True

def drew(player:list[dict],cards:list[dict]):
        card = cards.pop()
        player.append(card)
        return card.keys()
        

def computer_turn(computer:list[dict],cards:list[dict]):
    flag = True
    print("computer turn")
    while flag and get_total(computer) < 17:
        hand_printer(computer,"computer")
        card = list(drew(computer,cards))[0]
        print(f"computer drew: {card}")
    if get_total(computer) > 21:
        return
    else:
        return True
    





                
        







        

    
     

    

    
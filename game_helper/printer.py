from game_helper.calculator import get_total, get_score

def user_input():
    flag = True
    while flag:
        ans = input("do you  want to draw (y,n): ")
        if ans.lower() not in {"n","y"}:
            continue
        return ans


    
def hand_printer(hand:list[dict],who):
    cards = []
    for dic in hand:
        for key,value in dic.items():
            cards.append(value)
    total  = get_total(hand)
    print(f"{who} hand is: ",end="")
    print(*cards,end="")
    print(f" | Total : {total}")

def result_printer(player,computer):
    score = get_score(player,computer) 
    print(f"Final score: you {score[0]} | computer {score[1]}")
    if  score[0] > score[1]:
        if score[0] > 21:
            print("computer wins")
            return
        print("You Win")
        return 
    if score[1] > score[0]:
        if score[1] > 21:
            print("you win")
            return
        print("Computer Won")
        return 
    else:
        print("the game is a draw")
        return
    return




def get_total(player_dec:list[dict]): 
    total = 0
    A = False
    count = 0
    for dic in player_dec:
        for key,val in dic.items():
            if "a" == key:
                total += 11
                A = True
                count += 1
            else:
                total += val
    if A and total > 21:
        for i in range(count):
            total -= 10
            if total <= 21:
                return total
        return total
    return total

def get_score(player,computer):
    player_score = get_total(player)
    computer_score = get_total(computer)
    return player_score,computer_score


if __name__ == "__main__":
    print(get_total([{"a":[1,11]},{"a":[1,11]}]))
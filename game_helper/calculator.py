

def get_total(player_dec:list[dict]):
    total_player = 0
    with_11 = 0
    for dic in player_dec:   
        for key,value in dic.items():
            if "a" == key:
                with_11 += value[1]
                total_player += value[0]
            else:
                total_player += value
                with_11 += value
    if with_11 == total_player or with_11 > 21:
        return total_player
    return with_11

def get_score(player,computer):
    player_score = get_total(player)
    computer_score = get_total(computer)
    return player_score,computer_score

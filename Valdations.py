def input_name(x):

    if input(x).strip()=="":
        return False
    return x
        
def cek(who_player,x):
    if who_player["amaot"]<x:
        return False
    return True


def surprise_card(who_player):
    card=[{"name": "surprise",  "amaot":100},{"name": "command",  "amaot":100}]
    x=random.choice(card)
    if x["name"]=="surprise":
        who_player["amaot"]+=x["amaot"]
        print("Congratulations, 100 shekels has been added to your account.")
    elif x["name"]=="command":
        if not cek(who_player,board[place_new]["amount"]):
                print("Money's out, game's over.")
                return False
        print("100 shekels will be deducted from your account")
        who_player["amaot"]-=x["amaot"]
import Valdations as v
import date as d
import random

def actors_names():
    name_1=v.input_name("Enter the name of the first player.")
    name_2=v.input_name("Enter the name of the second player.")
    p1={"name":  name_1, "amaot": 1500, "location" : d.board[0]}
    p2={"name":  name_2, "amaot": 1500, "location" : d.board[0]}
    return p1,p2

 
def printi(p1,p2):
    print( f"""Player Name:  {p1["name"]},
    Amount of money: {p1["amaot"]},
    location: {p1["location"]},
    Player Name:  {p2["name"]},
    Amount of money: {p2["amaot"]},
    location: {p2["location"]}
    
           """)
    
def who_player(who_player,total_player,name_1,name_2):
    if total_player==0:
        who_player=name_1
    else:
        who_player=name_2
    return who_player


def dice_rolling():
    dice=random.randint(1,6)
    dice_1=random.randint(1,6)
    total_dice=dice+dice_1
    print(dice,dice_1)
    print(total_dice)
    return total_dice

def location_check(who_player,board,total_dice):
    for i in range(len(board)):
        
        if who_player["location"]==board[i]:
            place=i
    if place+total_dice>len(board):
        place_new=place+total_dice-len(board)
        who_player["amaot"]+=200       
    place_new=place+total_dice
    return place_new

def mov(who_player,place_new,who__doesn_now,board):
    who_player["location"]=board[place_new]
    print(who_player["location"])
    if who_player["location"][ "type"]=="property":
        if who_player["location"]["owner"]==None:
            buying_property(place_new,who_player,board)
    if who_player["location"][ "type"]=="property":        
        if who_player["location"]["owner"]==who__doesn_now["name"]:
            if not v.cek(who_player,board[place_new]["amount"]):
                print("Money's out, game's over.")
                return False
            who_player["amaot"]-=board[place_new]["rent"]
    if who_player["location"]["type"]== "tax":
        if not v.cek(who_player,board[place_new]["amount"]):
            print("Money's out, game's over.")
            return False
        who_player["amaot"]-=board[place_new]["amount"]
    if who_player["location"][ "type"]=="property":
        if who_player["location"]["owner"]==who_player["name"] or who_player["location"]["type"]== "parking":
            return
    if who_player["location"][ "type"]=="surprise":
        if v.surprise_card(who_player)== False:
    
            return False
        
        
        
        
        
def buying_property(place_new,p1,board):
    while True:
        property=input("Would you like to buy the property?").strip().lower()
        
        if property=="n":
            print("You decided not to buy, the turn passes to your opponent.")
            return
        elif property=="y":
            print(p1["amaot"])
            print(board[place_new]["price"])
            if p1["amaot"]>=board[place_new]["price"]:
                p1["amaot"]-=board[place_new]["price"]
                print(p1["amaot"])
                board[place_new]["owner"]=p1["name"]
                return
            elif p1["amaot"]<=board[place_new]["price"]:
                print("You don't have enough money to make the purchase.")
                return
        else:
            print("Wrong choice, choose again.")

            
    
    

def checking_player(total_player,p1,p2):
    # who_player=None
    # who__doesn_now=None
    if total_player % 2 == 0:
        who_player=p1
        who__doesn_now=p2
    if total_player % 2 ==1:
        who_player=p2
        who__doesn_now=p1
        print(who_player,who__doesn_now)
    return who_player,who__doesn_now

# def conductor_test(total_player):
    
#     if total_player


        
        
    
    
        
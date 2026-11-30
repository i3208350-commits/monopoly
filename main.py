import Valdations as v
import functions as f
import date as d


def munu():
    
    total_player=0
    p1,p2=f.actors_names()
    print(p1,p2)
   
   
    while True:
        who_player,who__doesn_now=f.checking_player(total_player,p1,p2)
        
        total_player+=1
        
        f.printi(p1,p2)
        if not v.input_name("If you want to move forward, press Enter."):
            total_dice=f.dice_rolling()
            place_new=f.location_check(who_player,d.board,total_dice)
            mov=f.mov(who_player,total_dice,who__doesn_now,d.board)
            if mov==False:
                break
        
            
munu()
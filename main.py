import random
logo = r"""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""
cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
def Blackjack_Game():
    interest=input("Do you want to play a game of blackjack? Type 'y' for yes and 'n' for no. ")
    if interest=="n":
        print(" ")
    elif interest=="y":
        print("\n"*30)
        print(logo)
        user_cards=[]
        for i in range(2):
            user_cards.append(random.choice(cards))
        sum1=sum(user_cards)
        print(f"Your cards: {user_cards}, current score: {sum1}")
        com_card1=random.choice(cards)
        com_cards=[]
        com_cards.append(com_card1)
        print(f"Computer's first card: {com_card1}")
        next_level=input("Type 'y' to get another card, type 'n' to pass: ")
        while next_level=="y":
            user_cards.append(random.choice(cards))
            sum1+=user_cards[-1]
            print(f"Your cards: {user_cards}, current score: {sum1}")
            print(f"Computer's first card: {com_card1}")
            next_level_2 = input("Type 'y' to get another card, type 'n' to pass: ")
            if next_level_2=="n":
                break
        print(f"Your final hand: {user_cards}, final score: {sum1}")
        while sum(com_cards)<=21:
            com_cards.append(random.choice(cards))
        print(f"Computer's final hand: {com_cards}, final score: {sum(com_cards)}")
        if sum1<=21 and sum(com_cards)>21:
            print("Opponent went over. You win 😀")
        elif sum1>21 and sum(com_cards)<=21:
            print("You lose 😭")
        elif sum1>21 and sum(com_cards)>21:
            if sum1<sum(com_cards):
                print("Opponent went over. You win 😀")
            else:
                print("You lose 😭")
        elif sum1==sum(com_cards):
            print("Match Drawn")
        Blackjack_Game()

Blackjack_Game()



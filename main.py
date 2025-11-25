from tkinter import *
import random

windows = Tk()
window = Frame(windows,)
window.grid()
windows.geometry("650x650+420+50")

frame = Frame(windows)



NPC_score = 0
Your_score = 0











def Rock():
    global player_result
    player_result = "Rock"
    lbl_entery.configure(text=player_result)
def Paper():
    global player_result
    player_result = "Paper"
    lbl_entery.configure(text=player_result)
def Scissors():
    global player_result
    player_result = "Scissors"
    lbl_entery.configure(text=player_result)
def Fire():
    global player_result
    player_result = "Fire"
    lbl_entery.configure(text=player_result)
def Sponge():
    global player_result
    player_result = "Sponge"
    lbl_entery.configure(text=player_result)
def Human():
    global player_result
    player_result = "Human"
    lbl_entery.configure(text=player_result)
def Gun():
    global player_result
    player_result = "Gun"
    lbl_entery.configure(text=player_result)
def Air():
    global player_result
    player_result = "Air"
    lbl_entery.configure(text=player_result)
def Water():
    global player_result
    player_result = "Water"
    lbl_entery.configure(text=player_result)







def run():
    global NPC_image
    global player_image
    global lbl_player
    global lbl_NPC
    global player_result
    global NPC_score
    global Your_score
    print("hi")
    NPC_List = []
    NPC = open("NPC_Result", "r")
    for line in NPC:
        NPC_List.append(line.rstrip("\n"))
    NPC.close()

    NPC_Result = NPC_List[random.randint(0, 8)]

    print("NPC played", NPC_Result)

    Win = []
    dictionary = open("Win_Dictionary", "r")
    for line in dictionary:
        Win.append(line.rstrip("\n"))
    dictionary.close()
    print(Win)
    X = 0
    if player_result == "Rock":
        player_image = PhotoImage(file="Rock.gif")
        lbl_player = Label(window, image= player_image)
    elif player_result == "Paper":
        player_image = PhotoImage(file="Paper.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Scissors":
        player_image = PhotoImage(file="Scissors.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Fire":
        player_image = PhotoImage(file="Fire.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Water":
        player_image = PhotoImage(file="Water.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Air":
        player_image = PhotoImage(file="Air.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Gun":
        player_image = PhotoImage(file="Gun.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Human":
        player_image = PhotoImage(file="Human.gif")
        lbl_player = Label(window, image=player_image)
    elif player_result == "Sponge":
        player_image = PhotoImage(file="Sponge.gif")
        lbl_player = Label(window, image=player_image)
    if NPC_Result == "Rock":
        NPC_image = PhotoImage(file="Rock.gif")
        lbl_NPC = Label(window, image= NPC_image)
    elif NPC_Result == "Paper":
        NPC_image = PhotoImage(file="Paper.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Scissors":
        NPC_image = PhotoImage(file="Scissors.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Fire":
        NPC_image = PhotoImage(file="Fire.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Water":
        NPC_image = PhotoImage(file="Water.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Air":
        NPC_image = PhotoImage(file="Air.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Gun":
        NPC_image = PhotoImage(file="Gun.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Human":
        NPC_image = PhotoImage(file="Human.gif")
        lbl_NPC = Label(window, image=NPC_image)
    elif NPC_Result == "Sponge":
        NPC_image = PhotoImage(file="Sponge.gif")
        lbl_NPC = Label(window, image=NPC_image)





    Win_message = "You win!!!"
    Lose = "You lost :("
    while X < 37:
        if player_result == NPC_Result:
            lbl_winner.configure(text="tie")
            X = 100
        elif player_result == Win[X]:
            if NPC_Result == Win[X + 1]:
                lbl_winner.configure(text="you win!")
                X = 100
                Your_score = Your_score + 1
            elif NPC_Result == Win[X + 2]:
                lbl_winner.configure(text="you win!")
                X = 100
                Your_score = Your_score + 1
            elif NPC_Result == Win[X + 3]:
                lbl_winner.configure(text="you win!")
                X = 100
                Your_score = Your_score + 1
            elif NPC_Result == Win[X + 4]:
                lbl_winner.configure(text="you win!")
                X = 100
                Your_score = Your_score + 1
            else:
                X = X + 4
        elif NPC_Result == Win[X]:
            if player_result == Win[X + 1]:
                lbl_winner.configure(text="you Lose!")
                X = 100
                NPC_score = NPC_score + 1
            elif player_result == Win[X + 2]:
                lbl_winner.configure(text="you Lose!")
                X = 100
                NPC_score = NPC_score + 1
            elif player_result == Win[X + 3]:
                lbl_winner.configure(text="you Lose!")
                X = 100
                NPC_score = NPC_score + 1
            elif player_result == Win[X + 4]:
                lbl_winner.configure(text="you Lose!")
                X = 100
                NPC_score = NPC_score + 1
            else:
                X = X + 4
        else:
            X = X + 4
    lbl_NPC_score.configure(text=NPC_score)
    lbl_Your_score.configure(text=Your_score)
    refresh()


lbl_empty = Label(window, text="")











btn_Rock = Button(window, text="Rock", command=Rock)
btn_Scissors = Button(window, text="Scissors", command=Scissors)
btn_Human = Button(window, text="Human", command=Human)
btn_Sponge = Button(window, text="Sponge", command=Sponge)
btn_Paper = Button(window, text="Paper", command=Paper)
btn_Air = Button(window, text="Air", command=Air)
btn_Water = Button(window, text="Water", command=Water)
btn_Gun = Button(window, text="Gun", command=Gun)
btn_Fire = Button(window, text="Fire", command=Fire)

btn_Enter = Button(window, text="Enter", command=run)

lbl_entery = Label(window, text="")
lbl_hand = Label(window, text="Your Hand:")


lbl_Your_score = Label(window, text="")
lbl_Your_score_title = Label(window, text="Your score")
lbl_NPC_score = Label(window, text="")
lbl_NPC_score_title = Label(window, text="NPC score")



NPC_image = PhotoImage(file="Rock.gif")
lbl_NPC = Label(window, image= NPC_image)

player_image = PhotoImage(file=(("Rock.gif")))
lbl_player = Label(window, image= player_image)

win_lose = PhotoImage(file="win_lose_image.gif")
lbl_win_lose = Label(window, image=win_lose)



lbl_winner = Label(window, text="")


def refresh():
    lbl_NPC.grid(row=0, column=0,)
    lbl_player.grid(row=0, column=10)

    lbl_Your_score_title.grid(row=4, column=9)
    lbl_Your_score.grid(row=4, column=10)

    lbl_NPC_score_title.grid(row=4, column=0)
    lbl_NPC_score.grid(row=4, column=1)
    lbl_winner.grid(row=0, column=5)

btn_Rock.grid(row=1, column=1)
btn_Fire.grid(row=1,column=2)
btn_Scissors.grid(row=1, column=3)
btn_Human.grid(row=1,column=4)
btn_Sponge.grid(row=1,column=5)
btn_Paper.grid(row=1,column=6)
btn_Air.grid(row=1,column=7)
btn_Water.grid(row=1, column=8)
btn_Gun.grid(row=1, column=9)
lbl_hand.grid(row=2, column=4)
lbl_entery.grid(row=2, column=5)
btn_Enter.grid(row=3, column=5)
lbl_win_lose.grid(row=5, column=0, columnspan=9)








refresh()

window.mainloop()
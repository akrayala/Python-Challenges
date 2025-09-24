Board = {"7":" ","8":" ","9":" ",
         "4":" ","5":" ","6":" ",
         "1":" ","2":" ","3":" "}
BoardKey = []
for key in Board:
    BoardKey.append(key)
def PrintBoard(Board):
    print(Board["7"] + "|" + Board["8"] + "|" + Board["9"])
    print("-+-+-")
    print(Board["4"] + "|" + Board["5"] + "|" + Board["6"])
    print("-+-+-")
    print(Board["1"] + "|" + Board["2"] + "|" + Board["3"])
    print("-+-+-")
def game():
    turn="X"
    count = 0
    for i in range(10):
        PrintBoard (Board)
        print(f"Its Your Turn {turn} move to which place?")
        move = input()
        if Board [move]== " ":
           Board[move] = turn
           count += 1
        else:
            print("This Place is filled \n Move to which place")
            continue
        if count >= 5:
            if Board["7"]==Board["8"]==Board["9"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["4"]==Board["5"]==Board["6"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["1"]==Board["2"]==Board["3"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["1"]==Board["4"]==Board["7"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["2"]==Board["5"]==Board["8"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["3"]==Board["6"]==Board["9"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["7"]==Board["5"]==Board["3"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
            elif Board["1"]==Board["5"]==Board["9"]!=" ":
                PrintBoard(Board)
                print("\n Game Over \n")
                print(f" ***** {turn} won *****")
                break
        if count== 9:
            print("\n Game Over\n")
            print("its a Tie")
        if turn == "X":
            turn="O"
        else:
            turn = "X"
    restart= input("Do you want to play again?(y/n)")
    if restart== "y"or restart == "Y":
        for key in BoardKey:
            Board[key]=" "
        game()
game()
                


import random

print(" КРЕСТИКИ-НОЛИКИ ")

while True:

    size = 0
    while size < 3 or size > 9:
        try:
            size = int(input("Введите размер поля (3-9): "))
            if size < 3 or size > 9:
                print("От 3 до 9!")
        except:
            print("Введите число!")
    
    
    mode = ""
    while mode != "1" and mode != "2":
        print("\n1 - Играть с другом")
        print("\n2 - Играть с роботом")
        mode = input("Выберите режим: ")
    
   
    board = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(".")
        board.append(row)
    

    player = random.choice(["X", "O"])
    print(f"\nПервым ходит: {player}")
    

    game_over = False
    while not game_over:
      
        print("\n   ", end="")
        for i in range(size):
            print(i+1, end=" ")
        print()
        
        for i in range(size):
            print(f"{i+1}  ", end="")
            for j in range(size):
                print(board[i][j], end=" ")
            print()
        
      
        if mode == "2" and player == "O":
            print("\nРобот думает...")
         
            robot = []
            for i in range(size):
                for j in range(size):
                    if board[i][j] == ".":
                        robot.append([i, j])
          
            if robot:
                row, col = random.choice(robot)
                board[row][col] = "O"
                print(f"Робот сходил: {row+1} {col+1}")
        else:
          
            good_move = False
            while not good_move:
                move = input(f"\nХод {player}. Введите строку и столбец: ")
                try:
                    numbers = move.split()
                    if len(numbers) == 2:
                        row = int(numbers[0]) - 1
                        col = int(numbers[1]) - 1
                        
                        if row >= 0 and row < size and col >= 0 and col < size:
                            if board[row][col] == ".":
                                board[row][col] = player
                                good_move = True
                            else:
                                print("Клетка занята!")
                        else:
                            print("Неверные координаты!")
                    else:
                        print("Введите два числа!")
                except:
                    print("Ошибка! Пример: 1 2")
        
       
        win = False
        for i in range(size):
            all_same = True
            for j in range(size):
                if board[i][j] != player:
                    all_same = False
                    break
            if all_same:
                win = True
                break
        
        
        if not win:
            for j in range(size):
                all_same = True
                for i in range(size):
                    if board[i][j] != player:
                        all_same = False
                        break
                if all_same:
                    win = True
                    break
        
        
        if not win:
            
            all_same = True
            for i in range(size):
                if board[i][i] != player:
                    all_same = False
                    break
            if all_same:
                win = True
            
          
            if not win:
                all_same = True
                for i in range(size):
                    if board[i][size-1-i] != player:
                        all_same = False
                        break
                if all_same:
                    win = True
        
       
        if win:
            print("\n   ", end="")
            for i in range(size):
                print(i+1, end=" ")
            print()
            
            for i in range(size):
                print(f"{i+1}  ", end="")
                for j in range(size):
                    print(board[i][j], end=" ")
                print()
            
            print(f"\n*** {player} ВЫИГРАЛ! ***")
            game_over = True
            continue
        
        
        full = True
        for i in range(size):
            for j in range(size):
                if board[i][j] == ".":
                    full = False
                    break
            if not full:
                break
        
        if full:
            print("\n   ", end="")
            for i in range(size):
                print(i+1, end=" ")
            print()
            
            for i in range(size):
                print(f"{i+1}  ", end="")
                for j in range(size):
                    print(board[i][j], end=" ")
                print()
            
            print("\n*** НИЧЬЯ! ***")
            game_over = True
            continue
        
       
        if player == "X":
            player = "O"
        else:
            player = "X"
    
   
    answer = input("\nСыграем еще? (да/нет): ").lower()
    if answer != "да" and answer != "д":
        print("Пока!")
        break
    print("\n" + "="*40) 
Board = [[" "," "," "],[" "," "," "],[" "," "," "]]


def show():
    '''Функция, показывающая состояние поля в момент игры'''
    print("  ", " 0 ", " 1 ", " 2 ")
    print("   -----------")
    for i,row in enumerate(Board):
        show_board = f"{i} | {" | ".join(row)} | "
        print(show_board)
        print("   -----------")


def iff():
    '''Функция спрашивает координаты клетки, после чего проверяет координаты на правильность и присваивает координаты к перменным'''
    while True:
        coord = input("Введите координаты своего хода по индексу от 0 до 2 через пробел: ").strip().split()
        print()
        if len(coord) != 2:
            print("Координаты должно быть всего 2, попробуйте ещё раз")
            print()
            continue
        if not "".join(coord).isdigit():
            print("В координатах должны быть только цифры, попробуйте ещё раз")
            print()
            continue
        x, y = coord
        x, y = int(x), int(y)
        if x < 0 or x > 2 or y < 0 or y > 2:
            print("Координаты должны не превышать 2 и не быть меньше 0, попробуйте ещё раз")
            print()
            continue
        if Board[x][y] != " ":
            print("Данная клетка уже занята, попробуйте заного")
            print()
            continue
        return x , y


def check_win():
    '''Функция проверяет игру на победу, перебирая координаты поля'''
    win = (((0,0),(0,1),(0,2)),
           ((1,0),(1,1),(1,2)),
           ((2,0),(2,1),(2,2)),
           ((0,0),(1,0),(2,0)),
           ((0,1),(1,1),(2,1)),
           ((0,2),(1,2),(2,2)),
           ((0,0),(1,1),(2,2)),
           ((2,0),(1,1),(0,2)))
    combo = []
    for wins in win:
        combo.append("".join([Board[w[0]][w[1]] for w in wins]))
    for comb in combo:
        if comb == "XXX":
            print("Выйграл крестик")
            return True
        elif comb == "000":
            print("Выйграл нолик")
            return True

    return False


def game():
    '''Функция ведёт основную часть игры и определяет ничью или победу'''
    hod = 0
    while True:
        hod = hod + 1
        if hod % 2 == 0:
            print("Ходит нолик")
        else:
            print("Ходит крестик")
        x, y = iff()
        if hod % 2 == 0:
            Board[x][y] = "0"
        else:
            Board[x][y] = "X"
        show()
        if check_win():
            break
        elif hod == 9:
            print("Ничья")
            break


def main():
    '''Функция для запуска функций'''
    show()
    game()


main()
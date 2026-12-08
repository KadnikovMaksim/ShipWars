from os import remove
from string import ascii_uppercase
from random import randint

letters = ascii_uppercase[:10]
last_inp_pl = []
last_inp_bt = []


def ret_cur(lst): # возвращает cur в виде [x, y] в списке lst, x, y = [0, 9]
    while True:
        a = list(input())
        if len(a) == 2:
            if a[0] in letters and a[1].isdigit() and int(a[1]) in range(1, 10):
                if [int(a[1]) - 1, letters.find(a[0])] not in last_inp_pl:
                    if lst[int(a[1]) - 1][letters.find(a[0])] != 5:
                        last_inp_pl.append([int(a[1]) - 1, letters.find(a[0])])
                        return [int(a[1]) - 1, letters.find(a[0])]
                    else:
                        print('Так ставить нельзя!')

                else:
                    print('Эта клетка уже использована!')
            else:
                print('НЕПРАВИЛЬНЫЙ ВВОД!!!')

        elif len(a) == 3 and a[0] in letters and ''.join(a[1:]) == '10':
            if [9, letters.find(a[0])] not in last_inp_pl:
                if lst[9][letters.find(a[0])] != 5:
                    last_inp_pl.append([9, letters.find(a[0])])
                    return [9, letters.find(a[0])]
                else:
                    print('Так ставить нельзя!')
            else:
                print('Эта клетка уже использована!')

        else:
            print('НЕПРАВИЛЬНЫЙ ВВОД!!!')

def shot(lst_bot): #возвращает 0 если мимо и 1 если попал и коорд [x, y]
    while True:
        a = list(input())
        if len(a) == 2:
            if a[0] in letters and a[1].isdigit() and int(a[1]) in range(1, 10):
                if [int(a[1]) - 1, letters.find(a[0])] not in last_inp_bt:
                    if lst_bot[int(a[1]) - 1][letters.find(a[0])] not in (0, 5):
                        print('Попал!!!')
                        return [1, [int(a[1]) - 1, letters.find(a[0])]]

                    else:
                        print('Мимо!')
                        return [0, [int(a[1]) - 1, letters.find(a[0])]]

                else:
                    print('Вы уже стреляли в эту клетку!')
            else:
                print('НЕПРАВИЛЬНЫЙ ВВОД!!!')

        elif len(a) == 3 and a[0] in letters and ''.join(a[1:]) == '10':
            if [9, letters.find(a[0])] not in last_inp_bt:
                if lst_bot[9][letters.find(a[0])] not in (0, 5):
                    print('Попал!!!')
                    return [1, [9, letters.find(a[0])]]

                else:
                    print('Мимо!')
                    return [0, [9, letters.find(a[0])]]

            else:
                print('Вы уже стреляли в эту клетку!')

        else:
            print('НЕПРАВИЛЬНЫЙ ВВОД!!!')






def gen_pole(lst):
    print(f'   {'   '.join(letters)}')
    for i in range(len(lst)):
        if i + 1 == 10:
            print(i+1, end=' ')
        else:
            print(i+1, end='  ')

        for j in lst[i]:
            if j == 67:
                print('🟩', end='  ')
            if j == 52:
                print('❌', end='  ')
            if j == 23:
                print('💦', end='  ')
            if j == 11:
                print('💥', end='  ')

            if j == 0:
                print('🌫️', end='  ')
            if j == 5:
                print('❌', end='  ')
            if j == 4:
                print('🟦', end='  ')
            if j == 3:
                print('🟩', end='  ')
            if j == 2:
                print('🟨', end='  ')
            if j == 1:
                print('🟧', end='  ')
        print()




def checker(s_i):
    b = s_i[0]
    if all(x[0] == b[0] for x in s_i) or all(x[1] == b[1] for x in s_i):
        return True
    else:
        return False

def painter(s_i, lst):
    for x in s_i:
        if (x[0] + 1) in range(10) and lst[x[0] + 1][x[1]] == 0:
            lst[x[0] + 1][x[1]] = 5
        if (x[1] + 1) in range(10) and lst[x[0]][x[1] + 1] == 0:
            lst[x[0]][x[1] + 1] = 5
        if (x[0] - 1) in range(10) and lst[x[0] - 1][x[1]] == 0:
            lst[x[0] - 1][x[1]] = 5
        if (x[1] - 1) in range(10) and lst[x[0]][x[1] - 1] == 0:
            lst[x[0]][x[1] - 1] = 5

        if (x[0] - 1) in range(10) and (x[1] - 1) in range(10) and lst[x[0] - 1][x[1] - 1] == 0:
            lst[x[0] - 1][x[1] - 1] = 5

        if (x[0] - 1) in range(10) and (x[1] + 1) in range(10) and lst[x[0] - 1][x[1] + 1] == 0:
            lst[x[0] - 1][x[1] + 1] = 5

        if (x[0] + 1) in range(10) and (x[1] - 1) in range(10) and lst[x[0] + 1][x[1] - 1] == 0:
            lst[x[0] + 1][x[1] - 1] = 5

        if (x[0] + 1) in range(10) and (x[1] + 1) in range(10) and lst[x[0] + 1][x[1] + 1] == 0:
            lst[x[0] + 1][x[1] + 1] = 5



def bot_gen():
    # внешний цикл чтобы если корабль вдруг не поставится,
    # то попробовать еще раз поставить все заново
    while True:
        f = 0
        lst_bot = [[0] * 10 for _ in range(10)]
        for i in range(4, 0, -1):
            if i == 4: k = 1
            if i == 3: k = 2
            if i == 2: k = 3
            if i == 1: k = 4
            for j in range(k): # сколько кораблей нужно ставить
                ornt = randint(1,2)
                if ornt == 1:
                    for _ in range(100): # пробует 100 раз поставить корабль может быть такое что из за рандом не сработает,
                        # так как не факт что за сто итераций он сгенерирует все занчения от 0 до 0
                        r_col = randint(0, 9)
                        r_row = randint(0, 10 - i)
                        tmp = [[x, r_col] for x in range(r_row, r_row + i)]
                        if checker(tmp) and all(lst_bot[x[0]][x[1]] == 0 for x in tmp):
                            for x in tmp:
                                lst_bot[x[0]][x[1]] = i
                            painter(tmp, lst_bot)
                            f = 1
                            break

                elif ornt == 2:
                    for _ in range(100):
                        r_col = randint(0, 10 - i)
                        r_row = randint(0, 9)
                        tmp = [[r_row, x] for x in range(r_col, r_col + i)]
                        if checker(tmp) and all(lst_bot[x[0]][x[1]] == 0 for x in tmp):
                            for x in tmp:
                                lst_bot[x[0]][x[1]] = i
                            painter(tmp, lst_bot)
                            f = 1
                            break
                if f == 0:
                    break
            if f == 0:
                break
        if f == 1:
            break


    #gen_pole(lst_bot)
    print('Бот расставил свои корабли!')
    return lst_bot

def bot_visterl(bot_shots, lst_pl, pole): #передаем список который создал пользователь
    if bot_shots:
        for x in bot_shots:
            if x[0] == 1:
                dr = randint(1, 4)
                if dr == 1:
                    sht = [x[1][0] - 1, x[1][1]]
                    if lst_pl[sht[0]][sht[1]] not in (0, 5):
                        bot_shots.append([1, sht])
                        pole[sht[0]][sht[1]] = 11  # кайри
                        return [1, sht]

                    else:
                        bot_shots.append([0, sht])
                        pole[sht[0]][sht[1]] = 23 #леброн
                        return [0, sht]

                if dr == 2:
                    sht = [x[1][0], x[1][1] - 1]
                    if lst_pl[sht[0]][sht[1]] not in (0, 5):  # бот ищет в списке своих попаданий последнее и по кресту обходит его, по кресту потому что в соседних клетках нельзя ставить корабли
                        bot_shots.append([1, sht])
                        pole[sht[0]][sht[1]] = 11  # кайри
                        return [1, sht]

                    else:
                        bot_shots.append([0, sht])
                        pole[sht[0]][sht[1]] = 23  # леброн
                        return [0, sht]
                if dr == 3:
                    sht = [x[1][0], x[1][1] + 1]
                    if lst_pl[sht[0]][sht[1]] not in (0, 5):
                        bot_shots.append([1, sht])
                        pole[sht[0]][sht[1]] = 11  # кайри
                        return [1, sht]
                    else:
                        bot_shots.append([0, sht])
                        pole[sht[0]][sht[1]] = 23  # леброн
                        return [0, sht]
                if dr == 4:
                    sht = [x[1][0] + 1, x[1][1]]
                    if lst_pl[sht[0]][sht[1]] not in (0, 5):
                        bot_shots.append([1, sht])
                        pole[sht[0]][sht[1]] = 11  # кайри
                        return [1, sht]
                    else:
                        bot_shots.append([0, sht])
                        pole[sht[0]][sht[1]] = 23  # леброн
                        return [0, sht]
            bot_shots.remove(x)
        else:
            while True:
                sht = [randint(0, 9), randint(0, 9)]
                if all(x[1] != sht for x in bot_shots):
                    break
            if lst_pl[sht[0]][sht[1]] not in (0, 5):
                bot_shots.append([1, sht])
                pole[sht[0]][sht[1]] = 11  # кайри
                return [1, sht]
            else:
                bot_shots.append([0, sht])
                pole[sht[0]][sht[1]] = 23  #леброн
                return [0, sht]

    else:
        while True:
            sht = [randint(0, 9), randint(0, 9)]
            if all(x[1] != sht for x in bot_shots):
                break
        if lst_pl[sht[0]][sht[1]] not in (0, 5):
            bot_shots.append([1, sht])
            pole[sht[0]][sht[1]] = 11  # кайри
            return [1, sht]
        else:
            bot_shots.append([0, sht])
            pole[sht[0]][sht[1]] = 23  # леброн
            return [0, sht]



def main():
    lst_pl = [[0] * 10 for _ in range(10)]
    print('Игра морской бой')
    gen_pole(lst_pl)
    print('Чтобы расставить корабли введите в консоль значения вида A1')

    # ввод данных
    for i in range(4, 0, -1):
        if i == 4: k = 1
        if i == 3: k = 2
        if i == 2: k = 3
        if i == 1: k = 4
        for n in range(k):
            tmp = []
            while True:
                for _ in range(i):
                    cur = ret_cur(lst_pl)
                    lst_pl[cur[0]][cur[1]] = i
                    tmp.append(cur)
                    gen_pole(lst_pl)

                if checker(tmp):
                    painter(tmp, lst_pl)
                    gen_pole(lst_pl)
                    break
                else:
                    for x in tmp:
                        lst_pl[x[0]][x[1]] = 0
                        last_inp_pl.remove([x[0], x[1]])
                    tmp.clear()

                    print('Вы ставите корабль не по правилам!')
    #механизм игры
    lst_bot = bot_gen()
    pole_dlya_shota = [[0] * 10 for _ in range(10)]
    print('Начало игры!')

    cnt_pl = 0 #счет игрока
    cnt_bt = 0# счет бота
    bot_shots = [] #куда бот стрелял
    pole = [[0] * 10 for _ in range(10)] # поле которое видит пользователь когда в него стреляет бот

    while True:
        if cnt_pl == 20:
            print('Выиграл игрок')
            break

        if cnt_bt == 20:
            print('Выиграл бот')
            break

        print('Выстрелите!')
        sh = shot(lst_bot)


        if sh[0] == 1:
            pole_dlya_shota[sh[1][0]][sh[1][1]] = 67
            print('вы попали')
            cnt_pl += 10
        elif sh[0] == 0:
            print('вы промазали')
            pole_dlya_shota[sh[1][0]][sh[1][1]] = 52

        gen_pole(pole_dlya_shota)

        out = bot_visterl(bot_shots, lst_pl, pole)
        if out[0] == 1:
            print('бот попал')
            cnt_bt += 1
        else:
            print('бот промазал')
        gen_pole(pole)




main()


# Флот каждого игрока состоит из 10 кораблей:
# 1 четырёхпалубный линкор (4 клетки);
# 2 трёхпалубных крейсера (по 3 клетки);
# 3 двухпалубных эсминца (по 2 клетки);
# 4 однопалубных катера (по 1 клетке).
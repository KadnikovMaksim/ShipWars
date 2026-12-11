from string import ascii_uppercase
from random import randint
from copy import deepcopy

letters = ascii_uppercase[:10]

last_inp = [] #хранятся клетки только для одного ввода пользователя/бота, после ввода очищается

def check_input():
    while True:
        a = list(input()) # A1 -> ['A', 1]
        if len(a) == 2 and a[0] in letters and a[1].isdigit() and int(a[1]) in range(1, 10):
            coord = [int(a[1]) - 1, letters.find(a[0])]
            if coord not in last_inp:
                last_inp.append([coord[0], coord[1]])  # добавляем в last inp
                return coord
            else:
                print('Эта клетка уже использована!')

        elif len(a) == 3 and a[0] in letters and ''.join(a[1:]) == '10':#чтобы не ломалось на A10
            coord = [9, letters.find(a[0])]
            if coord not in last_inp:
                last_inp.append([coord[0], coord[1]])  # перенес это сюда так как для проверки выстрела мы используем эту ф-иб и там можно было вводить одну клетку много раз и прибавлялся счет
                return coord
            else:
                print('Эта клетка уже использована!')

        else:
            print('НЕПРАВИЛЬНЫЙ ВВОД!!!')

def user_input():
    lst = [[0] * 10 for _ in range(10)]
    last_id = 0
    for i in range(4, 0, -1):
        if i == 4:
            k = 1
        if i == 3:
            k = 2
        if i == 2:
            k = 3
        if i == 1:
            k = 4

        for n in range(k):
            tmp = []
            while True:
                for _ in range(i):
                    print('Введите клетку!')
                    while True: # здесь цикл нужен чтобы проверить не занята ли клетка,
                        # это не сделанно в check_inp потому что она должна быть универ для выстрела
                        # и потому что check inp проверяет только ввод мы не передаем ей список клеток
                        cur = check_input()
                        if lst[cur[0]][cur[1]] != 23:
                            break
                        else:
                            print('Так ставить не по правилам!')


                    last_id += 1 #чтобы у каждого был уник номер

                    lst[cur[0]][cur[1]] = last_id
                    tmp.append(cur)
                    gen_pole(lst, 0)

                if checker(tmp):
                    blocker(tmp, lst)
                    gen_pole(lst, 0)
                    break
                else:
                    last_id -= i
                    for x in tmp: # в tmp хранится временный состав кораблей, который потом передается в checker()
                        last_inp.remove([x[0], x[1]])
                        lst[x[0]][x[1]] = 0 #удаляем неудачные клетки с поля
                    tmp.clear()#очищаем tmp чтобы поставить корабль заново
                    print('Вы ставите корабль не по правилам!')
    return lst




#Идея: списки отдельных коорд сортируются,
# далее мы по ним проходимся и смотрим что все лежат в одном напр и без разрывов
def checker(tmp):#[x, y]
    x = []
    y = []
    for i in range(len(tmp)):
        x.append(tmp[i][0])
        y.append(tmp[i][1])

    x.sort()
    y.sort()

    if len(set(y)) == 1 and all(a == b - 1 for a, b in zip(x, x[1:])):
        return True

    if len(set(x)) == 1 and all(a == b - 1 for a, b in zip(y, y[1:])):
        return True

    return False




def gen_pole(lst, p):
    print(f'   {'   '.join(letters)}')
    for i in range(len(lst)):
        if i + 1 == 10:
            print(i+1, end=' ')
        else:
            print(i+1, end='  ')

        for j in lst[i]:
            if j == -1:
                print('💦', end='  ')
            if j == 99:
                print('💥', end='  ')

            if j == 0:
                print('🌊', end='  ')
            if p == 0:
                if j == 23:
                    print('❌', end='  ')
            else:
                if j == 23:
                    print('🌊', end='  ')

            if j in range(1, 4 + 1):
                print('🟪', end='  ')
            if j in range(5, 10 + 1):
                print('🟩', end='  ')
            if j in range(11, 16 + 1):
                print('🟨', end='  ')
            if j in range(17, 20 + 1):
                print('🟧', end='  ')
        print()







#занятая клетка - леброн 23
def blocker(s_i, lst): #принимает список кораблей,
    # которые нужно выставить и поле на котором их нужно выставить
    for x in s_i:
        if (x[0] + 1) in range(10) and lst[x[0] + 1][x[1]] == 0:
            lst[x[0] + 1][x[1]] = 23
        if (x[1] + 1) in range(10) and lst[x[0]][x[1] + 1] == 0:
            lst[x[0]][x[1] + 1] = 23
        if (x[0] - 1) in range(10) and lst[x[0] - 1][x[1]] == 0:
            lst[x[0] - 1][x[1]] = 23
        if (x[1] - 1) in range(10) and lst[x[0]][x[1] - 1] == 0:
            lst[x[0]][x[1] - 1] = 23

        if (x[0] - 1) in range(10) and (x[1] - 1) in range(10) and lst[x[0] - 1][x[1] - 1] == 0:
            lst[x[0] - 1][x[1] - 1] = 23

        if (x[0] - 1) in range(10) and (x[1] + 1) in range(10) and lst[x[0] - 1][x[1] + 1] == 0:
            lst[x[0] - 1][x[1] + 1] = 23

        if (x[0] + 1) in range(10) and (x[1] - 1) in range(10) and lst[x[0] + 1][x[1] - 1] == 0:
            lst[x[0] + 1][x[1] - 1] = 23

        if (x[0] + 1) in range(10) and (x[1] + 1) in range(10) and lst[x[0] + 1][x[1] + 1] == 0:
            lst[x[0] + 1][x[1] + 1] = 23


# НЕ трогать норм пашет
def bot_gen():
    # внешний цикл чтобы если корабль вдруг не поставится,
    # то попробовать еще раз поставить все заново
    while True:
        f = 0
        lst_bot = [[0] * 10 for _ in range(10)]
        last_id = 0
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
                                last_id += 1
                                lst_bot[x[0]][x[1]] = last_id
                            blocker(tmp, lst_bot)
                            f = 1
                            break

                elif ornt == 2:
                    for _ in range(100):
                        r_col = randint(0, 10 - i)
                        r_row = randint(0, 9)
                        tmp = [[r_row, x] for x in range(r_col, r_col + i)]
                        if checker(tmp) and all(lst_bot[x[0]][x[1]] == 0 for x in tmp):
                            for x in tmp:
                                last_id += 1
                                lst_bot[x[0]][x[1]] = last_id
                            blocker(tmp, lst_bot)
                            f = 1
                            break
                if f == 0:
                    break
            if f == 0:
                break
        if f == 1:
            break


    #gen_pole(lst_bot)
    return lst_bot




def main():
    print('Морской бой ⚓️')

    print('''Как вы хотите расставить свои корабли?
    1. Вручную
    2. Автоматически''')

    while True:
        ans = input()
        if ans.isdigit() and int(ans) in (1, 2):
            break
        else:
            print('НЕВЕРНЫЙ ВВОД!!!')


    if int(ans) == 1:
        lst_pl = user_input()

        ships = deepcopy(last_inp)  # корабли игрока
    else:
        lst_pl = bot_gen()
        ships = []
        for x in range(len(lst_pl)):
            for y in range(len(lst_pl[x])):
                if lst_pl[x][y] not in (0, 23):
                    ships.append([x, y])



    last_inp.clear()  # так как он используется в обоих ф-ях
    lst_bt = bot_gen()
    print(lst_bt)


    print('Выберите сложность бота (1-5)')

    while True:
        strong = input()
        if strong.isdigit() and int(strong) in range(1, 6):
            break
        else:
            print('НЕВЕРНЫЙ ВВОД!!!')

    # списки для отрисовки досок
    pole_pl = [[0] * 10 for _ in range(10)]
    pole_bt = deepcopy(lst_pl)

    potop = []

    cnt_pl = 0
    cnt_bt = 0
    while cnt_bt < 20 and cnt_pl < 20:
        print('Выстрелите!')
        shot_pl = check_input()#выстрел пользователя
        potop.append(shot_pl)

        if lst_bt[shot_pl[0]][shot_pl[1]] not in (0, 23):
            pole_pl[shot_pl[0]][shot_pl[1]] = 99
            cnt_pl += 1

            nums = list(lst_bt[x[0]][x[1]] for x in potop)

            if all(n in nums for n in (1, 2, 3, 4)):
                print('Вы потопили четырёхпалубный линкор')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] in (1, 2, 3, 4)), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] in (1, 2, 3, 4):
                        potop.remove(x)

            elif all(n in nums for n in (5, 6, 7)):
                print('Вы потопили трёхпалубный крейсер')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] in (5, 6, 7)), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] in (5, 6, 7):
                        potop.remove(x)
            elif all(n in nums for n in (8, 9, 10)):
                print('Вы потопили трёхпалубный крейсер')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] in (8, 9, 10)), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] in (8, 9, 10):
                        potop.remove(x)
            elif all(n in nums for n in (11, 12)):
                print('Вы потопили двухпалубный эсминец')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] in (11, 12)), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] in (11, 12):
                        potop.remove(x)
            elif all(n in nums for n in (13, 14)):
                print('Вы потопили двухпалубный эсминец')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] in (13, 14)), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] in (13, 14):
                        potop.remove(x)
            elif all(n in nums for n in (15, 16)):
                print('Вы потопили двухпалубный эсминец')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] in (15, 16)), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] in (15, 16):
                        potop.remove(x)
            elif 17 in nums:
                print('Вы потопили однопалубный катер')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] == 17), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] == 17:
                        potop.remove(x)
            elif 18 in nums:
                print('Вы потопили однопалубный катер')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] == 18), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] == 18:
                        potop.remove(x)
            elif 19 in nums:
                print('Вы потопили однопалубный катер')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] == 19), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] == 19:
                        potop.remove(x)
            elif 20 in nums:
                print('Вы потопили однопалубный катер')
                blocker(list(x for x in last_inp if lst_bt[x[0]][x[1]] == 20), pole_pl)
                for x in potop:
                    if lst_bt[x[0]][x[1]] == 20:
                        potop.remove(x)
            else:
                print('Вы попали!')


        else:
            pole_pl[shot_pl[0]][shot_pl[1]] = -1
            print('Вы промахнулись')

        msrnt = randint(1, int(strong) % 5 + 2)  # miss or not
        if len(ships) > 0:
            rnd_sh = randint(0, len(ships) - 1)
        else:
            rnd_sh = 0

        if msrnt == 1:
            pole_bt[ships[rnd_sh][0]][ships[rnd_sh][1]] = 99
            ships.pop(rnd_sh)  # удаляем чтобы еще раз не стрелять
            cnt_bt += 1
            print('Бот попал!')
        else:
            print('Бот промазал!')



        print('''Показать доски?
        1. Да
        2. Нет''')

        while True:
            ans = input()
            if ans.isdigit() and int(ans) in (1, 2):
                break
            else:
                print('НЕВЕРНЫЙ ВВОД!!!')

        if int(ans) == 1:
            print('Доска бота (по которой выстреляете):')
            gen_pole(pole_pl, 0)
            print('Ваша доска (по ней стреляет бот):')
            gen_pole(pole_bt, 1)

        print(f'Счет бота: {cnt_bt}')
        print(f'Счет игрока: {cnt_pl}')


        if cnt_bt == 20:
            print('победил бот')
        if cnt_pl == 20:
            print('победил игрок')

main()



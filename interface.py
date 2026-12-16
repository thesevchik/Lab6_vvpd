import matrix


def start():
    while True:

        choice = input("Для начала выберите\n"
                       "-1 - Выйти из программы\n"
                       "1 - Запустить программу\n")

        if choice == -1:
            break

        else:

            print("Приветствую в программе для работы с матрицами")
            try:
                m, n = map(int, input("Введите количество "
                                      "строк и столбцов массива: ").split())
            except ValueError:
                print("Введите числа, а не строку")

            if m < 0 or n < 0:
                raise ValueError("Введите целые положительные числа: ")

            choice_matr = input("Выберите:\n"
                                "1 - создание матрицы вручную\n"
                                "2 - создание матрицы автоматически\n")

            if choice_matr == 1:
                raw_matrix = matrix.create_by_hand(m, n)
            else:
                raw_matrix = matrix.auto_create(m, n)

            while True:
                choice_funcs = input("Вас приветствует меню для работы с матрицами:\n"
                                     "exit - Выйти из программы\n"
                                     "s - Показать созданную матрицу\n"
                                     "a - Изменить элементы матрицы меньшие 10 на 42\n"
                                     "b - Вычесть из каждого ряда матрицы последний ряд\n"
                                     "c - Указать ряды в которых имеется 10\n"
                                     "d - Найти столбец с максимальным элементом\n"
                                     "e - Изменить элементы местами симметрично побочной диагонали\n")

                if choice_funcs not in ["exit", 's', 'a', 'b', 'c', 'd', 'e']:
                    raise ValueError("Неверный пункт")

                if choice_funcs == "exit":
                    break

                if choice_funcs == 's':
                    matrix.show_matrix(raw_matrix)

                if choice_funcs == 'a':
                    new_matrix = matrix.change_nums(raw_matrix)
                    print("Ваща изменённая матрица: ", new_matrix)

                if choice_funcs == 'b':
                    new_matrix = matrix.substract_last_row(raw_matrix)
                    print("Ваща изменённая матрица: ", new_matrix)

                if choice_funcs == 'c':
                    new_matrix = matrix.show_rows_with_ten(raw_matrix)
                    print("Ваща изменённая матрица: ", new_matrix)

                if choice_funcs == 'd':
                    new_matrix = matrix.find_column_with_max_elem(raw_matrix)
                    print("Ваща изменённая матрица: ", new_matrix)

                if choice_funcs == 'e':
                    new_matrix = matrix.change_by_secondary_diagonal(raw_matrix)
                    print("Ваща изменённая матрица: ", new_matrix)

import life_zone
import pyramid
def main():
    print('Задача 1:')#главная функция для последовательного запуска обеих задач
    life_zone.main()
    print('Задача 2:')
    pyramid.main()
if __name__ == "__main__":#точка входа при запуске файла
    main()
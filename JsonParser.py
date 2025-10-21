import requests
import json

class JsonParser:
    
    def __init__(self, url):
        self.url = url
        self.data = None

#Загружаю реально тупа данные из апи в джсон а потом ну реально из джсона в питон объект

    def download_data(self):
        success = False
        try:
            response = requests.get(self.url)

            if response.status_code == 200:
                self.data = response.json()
                with open('todos.json', 'w') as f:
                    json.dump(self.data, f, indent=4)
                print('Данные сохранены из сервера')
                success = True
            else:
                print(f'Ошибка сервера или клиента. status_code: {response.status_code}, используем резервный файл с данными')
        
        except Exception as e:
            print(f'Ошибка {e}')
        
        if not success:
            try:
                with open('test_todos.json', 'r') as f:
                    self.data = json.load(f)
                print('Данные загружены из резервного файла')
                success = True
            except Exception as e:
                print(f'Ошибка при чтении файла: {e}')
                success = False
        
        return success
    
#Реально щас анализировать буду кол-во задач, завершенные задачи, незавершенные задачи и юзеров
#с наибольшим числом выполеных задач

    def analuze_data(self):
        tasks_counter = len(self.data)
        completed_tasks = 0
        not_completed_tasks = 0
        top_users= {}

        #Завершенные и незавершенные задачи

        for i in self.data:
            if i['completed'] is True:
                completed_tasks += 1
            elif i['completed'] is False:
                not_completed_tasks +=1

        #Создаю словарь где ключи это айди юзеров а значения это кол-во выполненных задач

        for task in self.data:
            if task['completed']:
                user_id = task['userId']
                if user_id not in top_users:
                    top_users[user_id] = 0
                top_users[user_id] += 1

        #Ищу наивышее кол-во выполненных задач

        #Создаю список айди юзеров и нахожу максимальное кол-во выполненных задач
        completed_tasks_list = []
        for i in top_users:
            completed_tasks_list.append(top_users[i])
        top_user_completed_tasks = max(completed_tasks_list)

        #Создаю список из айди пользователей
        user_to_check = list(top_users.keys())

        # Удаляю лишних чмошников у которых кол-во задач меньше чем у топовых
        for user_id in user_to_check:
            if top_users[user_id] < top_user_completed_tasks:
                del top_users[user_id]
        # вывожу данные
        print(f'Всего выполнено задач: {tasks_counter}')
        print(f'Всего завершенных задач: {completed_tasks}')
        print(f'Всего незавершенных задач {not_completed_tasks}')
        print(f'ID пользователей с наивысшим числом выполненных задач: ')
        for user_id, tasks_count in top_users.items():
            print(f'Пользователь {user_id} - {tasks_count} задач')



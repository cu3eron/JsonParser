from JsonParser import JsonParser

if __name__ == '__main__':
    parser = JsonParser('https://jsonplaceholder.typicode.com/todos')
    parser.download_data()
    parser.analuze_data()
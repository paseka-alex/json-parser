import json
import pandas as pd
import sys

def convert_json(path):
    '''
    метод для парсинга джсона в эксель. базовые проверки есть ли файл + вытаскивание nested данных 
    колонки были в другому порядке, чисто чтобы удобнее было читать - переставила их
    '''
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"file '{path}' not found.")
        return
    except json.JSONDecodeError:
        print(f"file '{path}' is not a valid JSON.")
        return

    df = pd.json_normalize(data, 'Products', ['OrderID', 'Client', 'Total']) 
    
    cols = ['OrderID', 'Client'] + [col for col in df.columns if col not in ['OrderID', 'Client', 'Total']] + ['Total']
    df = df[cols]

    df.to_excel("info.xlsx", index=False)
    print("loaded info to excel file")

if __name__ == '__main__':
    convert_json("info.json")

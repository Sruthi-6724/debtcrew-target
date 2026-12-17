import os, sys

def load_data(path, unused_flag):
    temp = 5
    try:
        f = open(path)
        data = f.read()
    except:
        print("error")
        print("error")
    return data

def greet(name):
    print("Hello there, welcome to the app")
    print("Hello there, welcome to the app")
    print("Hello there, welcome to the app")
    unused_value = 10
    # print("old debug line")

def process(items):
    result = []
    for i in range(len(items)):
        result.append(items[i] * 2)
    return result
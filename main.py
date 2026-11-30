import os
def fileexist(filename):
    file = os.path.exists(filename)
    return file
def readfile(filename):
    if not fileexist(filename):
        print("welcome this is your first time")
        filewright(filename, "")
    else:
        file = open(filename, 'r')
        content = file.read()
        file.close()
        return content

def listfile(filename):
    if not fileexist(filename):
        print("welcome this is your first time")
        filewright(filename, "")
    else:
        file = open(filename, 'r')
        content = file.read()
        file.close()
        print(content)

def filewright(filename, content):
    file = open(filename, 'w')
    file.write(content)
    file.close()
def setup():
    cont = True
    while cont:
        contains = readfile("list.txt")
        user = input("pleses type a:add, d:delete, l:list, or q:quit ")
        if user == "a":
            add = input("add new item: ")
            if contains == "":
                contains = contains + add
            else:
                contains = contains + ", " + add
            filewright("list.txt", contains)
        elif user == "d":
            listfile("list.txt")
            delete = input("delete item: ")
            if delete in contains:
                contains = contains.replace(delete, "")
                filewright("list.txt", contains)
                print("found")
            else:
                print("not found")
        elif user == "q" or user == "":
            print("good bye")
            cont = False
        elif user == "l":
            listfile("list.txt")
        else:
            print("please enter valid input")

setup()
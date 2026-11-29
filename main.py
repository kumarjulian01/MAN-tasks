import contextlib
import os
from operator import contains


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
        if content == "" or content == " ":
            print("welcome you have nothing to do today")
            return content
        else:
            print("you have some thing in you list: ", content)
            return content

def filewright(filename, content):
    file = open(filename, 'w')
    file.write(content)
    file.close()
def setup():
    cont = True
    while cont:
        contains = readfile("list.txt")
        user = input("pleses type a:add, d:delete, or q:quit ")
        if user == "a":
            add = input("add new item: ")
            contains = contains + add
            filewright("list.txt", contains)

        elif user == "d":
            delete = input("delete item: ")
            if delete in contains:
                contains = contains.replace(delete, "")
                filewright("list.txt", contains)
                print("found")

            else:
                print("not found")
        elif user == "q":
            print("good bye")
            cont = False

        else:
            print("please enter valid input")





setup()
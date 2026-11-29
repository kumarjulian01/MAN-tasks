import contextlib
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
        if content == "" or content == " ":
            print("welcome you have nothing to do today")
        else:
            print("hello you have some thing in you list: ", content)

def filewright(filename, content):
    file = open(filename, 'w')
    file.write(content)
    file.close()

def run():
    readfile("list.txt")

run()
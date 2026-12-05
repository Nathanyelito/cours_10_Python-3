def task1():
    note = 'The agent\'s password is "falcon"'
    print(note)


def task2():
    liste = f"Ma liste de course est :\n \t -Lait \n \t -Fraise\n \t -Banane"
    print(liste)
task2()

def task3():
    note = ["a","a","A","e","5"]
    for i in note:
        print(ord(i))
    print(note)



def task4():
    secret = "!nwot eht fo tuo og"
    print(secret[::-1])
task4()

def task5():
    code = "sad"
    code = code.replace("s","d")
    print(code)
task5()

def task6(text,step):
    enc = ""
    for l in text:
        num = ord(l)
        num += step
        enc += chr(num)
    print(enc)

task6("J'ai faim", 5)
def task7(text,step):
    dec = ""
    for l in text:
        num = ord(l)
        num -= step 
        dec += chr(num)
    print(dec)
task7("O,fn%kfnr",5)
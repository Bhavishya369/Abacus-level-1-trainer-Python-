import random
import time
import win32com.client

speaker=win32com.client.Dispatch("SAPI.SpVoice")

numbers = []
flag=True
g=1
a = float(input("Enter Delay Btw numbers : "))
h=5


while flag:
    numbers = [random.randint(-9, 9) for _ in range(10)]
    if 0 in numbers:
        continue
    else:
        flag=True
    for i in range(0,10):
        if sum(numbers[:i+1])<=9 and sum(numbers[:i+1])>=0:
            if i==9:
                time.sleep(1.5)
                for i in numbers:
                    print(i)
                    speaker.Speak(i)
                    speaker.Rate=h
                    time.sleep(a)
                print("\n\nsum :", sum(numbers),"\n\n")
                b = input("""# Enter to continue
# "q" to quit
# "e" to change Delay Btw Numbers
# "s" to change speed of Dictating\n""")
                if b == "q":
                    flag=False
                    print("\nTotal Run : ",g)
                elif b=="e":
                    a = float(input("\nEnter Delay Btw numbers : "))
                    g+=1
                elif b=="s":
                    h=int(input(f"Enter speed of Dictating\n-10  -> very slow\n0    -> normal\n10   -> very fast\ncurrent speed : {h}\n"))
                else:
                    g += 1
        else:
            break



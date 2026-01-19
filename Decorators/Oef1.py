from functools import wraps
import random

def remember(f):
    myList= []
    @wraps(f)
    def wrapper(*args): 
        print(*args)
        if(myList.__contains__(*args)):
            print("You have asked this before")
            return
        else:
            myList.append(*args)
            print('question saved!')
            return f(*args)

    return wrapper

@remember
def magic_eight_ball(question):
    answers = ["It is certain", "It is decidedly so", "Without a doubt", "Better not tell you now", "Cannot predict now", "Maybe rephrase the question", "Don’t count on it", "My reply is no", "Outlook not so good"]
    r = random.randint(0, len(answers)-1)

    print(answers[r])
    return


while(True):    
    print("ask a question")
    magic_eight_ball(input())
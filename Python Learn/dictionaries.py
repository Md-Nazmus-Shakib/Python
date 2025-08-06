# me={
#     'name':'shakib',
#     'age':23
#
# }
# me['id']='A+'
# del me['id']
#
# print(me)
#
# for key, value in me.items():
#     print(key, "->" ,value)
# me.update({id}:)
chat={
    'hi':'Hello',
    'how are you?':'Always fine, and you?',
    'i am fine':'Glad to know,ciao!',
    'who are you?':'I am Suka, your personal assistant.',
    'what is your gender?':'I am robale..!\nHaHaHa i have no gender i am a robot, my creator is boss of bosses, father of fathers, The Great "n19k".',
    'wow, great':'Thanks!',
    'what is your name?':'I am Suka'

}
print("Welcome!!! I am SUKA. Here to chat with you......")
print("You have only 100 token. You can ask me only 100 questions.\nIf you want more than this you have to be a premium member.")
print()
print()
print()
def addPrompt():
    s1=input("You want to add something to train the our SUKA?\nif you then press 'y' else 'n'\n-->")
    s1=s1.lower()
    if s1=='y':
        x=input("How many question do you want to upload?\n -->")
        x=int(x)
        for i in range(1,x+1):
            print("NB: IF you add any question please do remember to add queston mark '?'\nif it is normal chat then no need to add any question mark ")
            q=input("Enter Quextion? ->  ")
            a=input("Enter answer : ")
            chat[q]=a
        print("Thanks for constribution....\nAdios from 'n19k'")
    goodBye()
def goodBye():

    print("if you want to contributing the program press 'y'\nif you want to continue chat press 'c'\nelse press 'n' ")
    s=input("-->")
    s=s.lower()
    if s=='y':
        addPrompt()
        exit()
    elif s=='c':
        chatchut()
    else:
        print("Thanks for being with us..kudos")
        exit()

def chatchut():
    print("SUKA : "+'Hi! I am SUKA...')
    for i in range(0,10):

        s=input("SUKA's Friend : ")
        s=s.lower()
        if s in chat:
            print("SUKA : ",chat[s])
        elif s=='stop':
            print("SUKA : "+"Good Bye from SUKA, my friend.")
            break
        elif s =='-add':
            addPrompt()
        else:
            print("SUKA : "+"Can't understand...If you want to add something just type '-add' ")
    goodBye()


chatchut()



import random 

rus_eng_dict =  {"Да":"Yes",
             "Нет":"No",
             "Привет":"Hi",
             "Спасибо": "Thank you",
             "Пожалуйста" : "Please/You're welcome",
             "Пока":"Bye",
             "Вода":"Water",
             "Хлеб" :"Bread",
             "Хорошо" :"Good / Well",
             "Понимать":"To understand"}

print("----------- Write Russian word According To shown on screen -------------")
print("----------- For Quit Type stop! ------------")
print("\n\n");

inp = None 


while True:
    if inp == "stop!":
        break
    if inp == "skip!":
        inp = None
        continue   
    ran_word = random.randint(0,len(rus_eng_dict) - 1)
    k , v = list(rus_eng_dict.items())[ran_word]
    print(f"{k} : {v}")
    print("\n")
    inp = input("Type russian : ")
    if inp == k:
        print("Bingo")
    if inp == None:
        print("Not matched")
    




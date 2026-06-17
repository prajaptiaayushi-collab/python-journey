score = 0 
user_answer=[]
correct_answers = ["C", "A", "B", "A"]

def check_answer(user,correct): #FORMAL  PARAMETER
  
    if user == correct :
        print("Correct answer")
        return 1
    else:
        print("Wrong answer ")
        return 0

    

print("This quiz is to check ur gk")
print("1 . Who was the first Prime Minister of India?  ")
print("A. Narendra Modi")
print("B. Indira Gandhi ")
print("C. Jawaharlal Nehru ")
print("D. Meloni")
us = input("Enter ur option-").upper()
user_answer.append(us) 
score = score + check_answer(us,'C') #ACTUAL PARAMETER
print("-------------------------------------------------")

print("2 . Which river is known as the 'Ganga of the South'?  ")
print("A. Godavari")
print("B. Krishna")
print("C. Kaveri")
print("D. Narmada")
us = input("Enter ur option-").upper() 
user_answer.append(us) 
score = score + check_answer(us,'A')
print("-------------------------------------------------")

print("3 . Which Indian state is known as the 'Land of Five Rivers'? ")
print("A. Haryana")
print("B. Punjab")
print("C. Rajasthan")
print("D. Gujrat ")
us = input("Enter ur option-").upper() 
user_answer.append(us) 
score = score + check_answer(us,'B')

print("4 . Which is the national animal of India? ")
print("A. Bat")
print("B. Piegon")
print("C. Peacock")
print("D. Crow ")
us = input("Enter ur option-").upper() 
user_answer.append(us) 
score = score + check_answer(us,'C')


print("Score-"," ", score , " / 5 " )
print("Your answers:",user_answer)
for i in range(len(user_answer)):

    if user_answer[i] == correct_answers[i]:
        print("Question", i+1, "Correct")

    else:
        print("Question", i+1, "Wrong")
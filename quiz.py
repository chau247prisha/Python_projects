
questions=("How many elements are there in the periodic table?: ", 
           "Which animal lays the largest egg?: ", 
           "What is the capital of Bulgaria?: ",
           "Which acid is present in lemon?: ",
           "How many euros make a dollar?: ")

options=(("A. 116", "B. 117", "C. 118", "D. 120"), 
         ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"), 
         ("A. Sofia", "B. Vienna", "C. Berlin", "D. Rome"), 
         ("A. Acetic", "B. Citric", "C. Nitric", "D. Hydrochloric"), 
         ("A. 0.34", "B. 0.46", "C. 0.86", "D. 0.69"))
answers=("C", "D", "A", "B", "C")
guesses=[]
score=0
question_num=0

for question in questions:
    print("------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    
    
    guess = input("Enter (A, B, C, D: )").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score+=1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer.")
    question_num+=1    


print("------------------")
print("     RESULTS      ")
print("------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score/ len(questions) *100)
print(f"Your score is {score}%")




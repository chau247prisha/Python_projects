questions = [
    ["Who is called the King of Greek Gods?", "Poseidon", "Zeus", "Thor", "Hades", 2],
    ["Which one of the following is not written by Shakespeare?", "Taming of the Shrewd", "Midsummer night's dream", "Hamnet", "Emma", 4],
    ["Who painted the Mona Lisa?", "Michaelango", "Vincent van Gogh", "Leonardo da Vinci", "Claude Monet", 3],
    ["Who has the most Oscars for Best Actress?", "Merly Streep", "Katherine Hepburn", "Audrey Hepburn", "Marilyn Monroe", 2], 
    ["Who wrote the Odyssey?", "Homer", "Horace", "Ovid", "Virgil", 1],
    ["Which two Greek Gods competed for the patronage of Athens?", "Zeus and Poseidon", "Apollo and Artemis", "Athena and Poseidon", "Hera and Aphrodite", 3],
    ["Who founded Rome?", "Hector", "Aeneas", "Achilles", "Patroclus", 2],
    ["Who wrote Wuthering Heights?", "Emily Bronte", "Charlotte Bronte", "Jane Austen", "Anne Bronte", 1],
    ["Which one of the following was not a Bennett sister from Pride and Prejudice?", "Jane", "Elizabeth", "Lydia", "Cathy", 4],
    ["What was Charlotte Bronte's pen name?", "Charles Benedict", "Currer Bell", "Christopher Byron", "Cornelius Bartram", 2]
]

prizes = [100000, 150000, 200000, 250000, 500000, 550000, 600000, 700000, 800000, 1000000]
sum=0
i=0

for question in questions:
   
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")

    #check whether the answer is correct
    ans = int(input("Enter your answer: 1 for a/2 for b/3 for c/ 4 for d: "))
    if question[5]==ans:
        print("Correct!")
    else: 
        print(f"Incorrect answer. The correct answer is {question[question[5]]}")
        break
    sum+=prizes[i]
    print(f"You've won {sum}")
    i+=1
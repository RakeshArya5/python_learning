# This is my first Python file for a quiz application
print("Welocome to the Quiz ")

score = 0
total_quesitons = 3
for q in range(1, total_quesitons + 1):
    # question no 1---
    if q == 1:
        print("\nQuestion 1: ")
        print("What is the output of 3 + 2 * 2 ?")
        print("a) 10")
        print("b) 7")
        print("c) 9")
        print("d) 8")
        correct_answer  = "b"
    
    if q == 2:
        print("\nQuestion 2: ")
        print("What will this code print? -- print('Hello' + 'World')")
        print("a) Hello + World")
        print("b) HelloWorld")
        print("c) Hello World")
        print("d) hello  world")
        correct_answer  = "b"
    
    if q == 3:
         print("\nQuestion 3: ")
         print("Which data type stores text in Python?")
         print("a) int")
         print("b) str")
         print("c) float")
         print("d) Bool")
         correct_answer  = "b"
    
    user_answer = input("Your Answer (a/b/c/d) ").lower()
    # check correctness
    if user_answer == correct_answer:
        print("Correct!")
        score+=1
    else:
        print("Wrong Answer, the correct answer is ",correct_answer)

# final report
print("Your Total Score is: ",score, "/",total_quesitons)

# provide feedback
if score == total_quesitons:
    print("Excellant! Perfect Score")
elif score == (total_quesitons - 1):
    print("Good JOb! Keep Practicing ")
else:
    print("Try Again")


# basic git commands
# git init
# git add quiz_app.py
# git commit -m "Initial commit of quiz application"
# git branch -M main
# git remote add origin <repository-url>
# git push -u origin main
# git status
# git log
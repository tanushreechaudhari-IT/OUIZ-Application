print("Welcome to the QUIZ ! Let's start with the Questions")

Questions = [
    "1. Which language you are pursuing?",
    "2. What is the output of 4+4?",
    "3. Write any one data types in python?",
    "4. Which symbol is used for comment?",
    "5. Which data type store decimal values?"
]

answers = ["python","8","int","#","float"]

score = 0

for i in range(len(Questions)):
    print(Questions[i])
    user = input("Enter your answers:")


    if user.lower() == answers[i]:
       print("Answer is correct")
       score = score+1
    else:
       print("wrong answer!")
    if score==5:
      print("Weldone! ")
    else:
       print("good luck next time!")

print("Your final score is ",score,"/5")



   


print("--------MILIND COMPUTER QUIZ--------")
playing = input("DO YOU WISH TO PLAY?(Y/n): ")
if playing != "Y":
    quit()
print("Let's Begin!")
score = 0
q1 = input("What color is the sky?: ")
if q1.lower() == "blue":
    print("CORRECT!")
    score += 1
else:
    print("INCORRECT!")

q1 = input("How many legs does a dog have?: ")
if q1.lower() == "four":
    print("CORRECT!")
    score += 1
else:
    print("INCORRECT!")
    
q1 = input("What is 2 + 2?: ")
if q1.lower() == "four":
    print("CORRECT!")
    score += 1
else:
    print("INCORRECT!")
    

q1 = input("What do bees make? : ")
if q1.lower() == "honey":
    print("CORRECT!")
    score += 1
else:
    print("INCORRECT!")
    

q1 = input("What is the opposite of hot? : ")
if q1.lower() == "cold":
    print("CORRECT!")
    score += 1
else:
    print("INCORRECT!")
    

if score >= 4:
    print(f"YOUR FINAL SCORE IS...{score}!!")
    print("CONGRATULATIONS!")
elif 2<= score < 4:
    print(f"YOUR FINAL SCORE IS...{score}!!")
    print("GOOD! YOU CAN DO BETTER!")
else:
    print(f"YOUR FINAL SCORE IS...{score}!!")
    print("AWW! IT'S OKAY GL NEXT TIME :)!")

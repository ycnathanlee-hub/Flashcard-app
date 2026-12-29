import csv
import os
import random
import re
import sys
import time


def main():
    while True:
        os.system('cls')

        print("""
        === Flashcard App ===

        1. Create flashcard
        2. View flashcards
        3. Start quiz
        4. Delete flashcard
        5. View statistics
        6. Quit (or Ctrl + c)

        """)
        try:
            choice = int(input("Enter choice (number): ").strip())
        except KeyboardInterrupt:
            sys.exit("\nGoodbye !!!") 
        except ValueError:
            print("⚠️   Must enter a number")
            continue
        except EOFError:
            return
        else:
            if choice in range(1,7):
                match choice:
                    case 1:
                        Flashcard_create()
                    case 2:
                        Flashcard_view()
                    case 3:
                        Flashcard_quiz()
                    case 4:
                        Flashcard_delete()
                    case 5:
                        os.system('cls')
                        try:
                            correct, incorrect, average = View_statistics()
                        except TypeError:
                            print(View_statistics())
                        else:
                            print(f"""
                            === Your statistics: ===
                            
                            ✅  Correct: {correct}
                            ❌  Incorrect: {incorrect}
                            %   Average correct: {average}%
""")
                            try:
                                print("\nCtrl + c to exit...")
                                time.sleep(1000000)
                            except KeyboardInterrupt:
                                continue

                    case 6:
                        sys.exit("\nGoodbye !!!") 
                        
                continue
            else:
                print("⚠️   Must enter a number betwene 1-6")
                continue
    

def Flashcard_create():
    while True:
        os.system('cls')
        Subject = input("Subject: ").strip()
        Question = input("Question: ").strip()
        Answer = input("Answer: ").strip()

        if Subject and Question and Answer:
            Flashcard = {"Subject" : Subject,
                        "Question" : Question,
                        "Answer" : Answer}
            
            FileExist = False
            try:
                with open("Flashcard.csv", "r") as file:
                    FileExist = True
            except FileNotFoundError:
                FileExist = False

            with open("Flashcard.csv", "a", newline="") as file:
                Writer = csv.DictWriter(file, fieldnames=["Subject", "Question", "Answer"])
                if not FileExist:
                    Writer.writeheader()
                Writer.writerow(Flashcard)

            print("\nFlashcard saved")
            NewFlashcard = input("Do you want to write another flashcard? (y/n): ").lower().strip()
            if NewFlashcard == "y":
                continue
            else:
                return
        else:
            print("Invalid subject or question or answer")
            continue 
        return

def Flashcard_view():
    os.system('cls')
    try:
        with open("Flashcard.csv", "r") as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                print(f"""
        \nFlashcard: {i+1}
        Subject: {row["Subject"]}
        Question: {row["Question"]}
        Answer: {row["Answer"]}""")
                
            try:
                print("\nCtrl + c to exit...")
                time.sleep(1000000)
            except KeyboardInterrupt:
                return
    except FileNotFoundError:
        print("No flashcard yet...")
        return
        

def Flashcard_quiz():
    QuizLen = 0
    while True:
        try:
            QuizLen = int(input("How many question you want to do? ").strip())
            if QuizLen <= 0:
                raise ValueError
            break
        except ValueError:
            print("Enter a valid number")
            continue

    with open("Flashcard.csv", "r") as file:
            reader = csv.DictReader(file)
            array = []
            wrongAnswer = []
            Score = 0
            for row in reader:
                array.append(row)

            for i in range(QuizLen):
                try:
                    row : dict = random.choice(array)
                except IndexError:
                    QuizLen = i
                    break

                print(f"""\nScore: {Score}/{i}
        Subject: {row["Subject"]}
        Q{i + 1}: {row["Question"]}""")
                
                UserAnswer = input("Answer: ").lower().strip() 
                RealAnswer = str(row["Answer"]).lower().strip()
                result = check_answer(UserAnswer, RealAnswer)
                if result == "✅Correct":
                    Score += 1
                elif result == "❌Incorrect" or UserAnswer == "":
                    row.update({"YourAnswer" : UserAnswer})
                    wrongAnswer.append(row)
                
                print(result)

                input("⏎ Enter to go ot next question")
                array.remove(row)

            os.system('cls')
            print(f"Your quiz result: {Score} out of {QuizLen} ({calculate_accuracy(Score, QuizLen)}%)")
            if wrongAnswer:
                print("\nYour wrong question are:")
                for row in wrongAnswer:
                    print(f"""\n        Subject: {row["Subject"]}
            Question: {row["Question"]}
            ❌ Your answer: {row["YourAnswer"]}
            ✅ Correct answer: {row["Answer"]}""")
                    
            Edit_statistic(Score,QuizLen)
            print("\nCtrl + c to exit...")
            try:
                time.sleep(1000000)
            except KeyboardInterrupt:
                return

def Flashcard_delete():
    os.system('cls')
    with open("Flashcard.csv", "r") as file:
        reader = list(csv.DictReader(file))
        count = len(reader)

        if count == 0:
            print("There is no flashcard to delete")
            return
        
        for i, row in enumerate(reader):
            print(f"""
    \nFlashcard: {i+1}
    Subject: {row["Subject"]}
    Question: {row["Question"]}
    Answer: {row["Answer"]}""")

        while True:    
            try:
                choice = int(input("\nEnter the number of the flashcard to delete: ").strip())
                if choice < 1 or choice > count:
                    raise ValueError
            except ValueError:
                print("Enter a valid number")
            else:
                break
        reader.pop(choice - 1)
        with open("Flashcard.csv", "w", newline="") as WriteFile: 
            Writer = csv.DictWriter(WriteFile, fieldnames=["Subject", "Question", "Answer"])
            Writer.writeheader()
            Writer.writerows(reader)

    print("Flashcard successfully delete")
    try:
        print("\nCtrl + c to exit...")
        time.sleep(1000000)
    except KeyboardInterrupt:
        return

def View_statistics():
    try: 
        with open("statistics.txt", "r") as file:
            search = re.search(r"^correct:(\d+),incorrect:(\d+),average_correct:(\d+)$", str(file.readline()))
            return [int(search.group(i)) for i in range(1,4)]
    except FileNotFoundError:
        return "You have no statistics yet"

def Edit_statistic(Score,QuizLen):
    try: 
        with open("statistics.txt", "r") as file:
            try:
                correct, incorrect, average = View_statistics()
            except TypeError:
                print(View_statistics())
            else:
                correct += Score
                incorrect += QuizLen - Score
                average = calculate_accuracy(correct, correct+incorrect)
                with open("statistics.txt", "w") as file:
                    file.writelines(f"correct:{correct},incorrect:{incorrect},average_correct:{average}")
    except FileNotFoundError:
        with open("statistics.txt", "w") as file:
            file.writelines(f"correct:{Score},incorrect:{QuizLen-Score},average_correct:{calculate_accuracy(Score, QuizLen)}")

def check_answer(UserAnswer, CorrectAnswer):
    if UserAnswer == CorrectAnswer:
        return "✅Correct"
    else:
        return "❌Incorrect"

def calculate_accuracy(correct, total):
    if total == 0:
        return 0
    return round(correct / total * 100)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nGoodbye !!!") 
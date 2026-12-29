# Flashcard

### Video Demo

[Watch my project demonstration](https://youtu.be/-I9heY1jMb8?si=IxvHGeEwFSM9I1QH)

## Description

Flashcard is a command-line apps written in Python that helps students revise and do quizzes to test their knowledge. The program allows users to create flashcards, view saved flashcards, complete quizzes, delete flashcards, and review their performance statistics.

I chose this project because I wanted to create something useful for studying as I am a student. Flashcards are commonly used to remember information, and I thought building a flashcard apps would be a good opportunity to apply the Python concepts I learned throughout CS50P.

## Features

When the program starts, it displays a menu with six options.

1. **Create flashcard** — Users enter a subject, question, and answer.
2. **View flashcards** — Users can view their saved flashcards, including their flashcard subjects, questions, and answers.
3. **Start quiz** — Users choose how many questions to quiz on. The program randomly selects flashcards and checks each answer. During a quiz, the program tracks the user's score and marks user answer in live time. At the end, it display users a report of their result, including number of correct, incorrect, accuracy percentage, and show the wrong answered questions alongside with the correct answer and user incorrect answer
4. **Delete flashcard** — Users select a flashcard by its corresponding number to remove it from the saved collection.
5. **View statistics** — Users can see their full report on their total correct answers, incorrect answers, and accuracy percentage.
6. **Quit** — The program closes when the user selects this option.

## Project Files

### `project.py`

This file contains the main program. The `main()` function displays the menu and directs the user to the appropriate function. Other functions handle creating, viewing, deleting, and testing flashcards.

The program also includes functions for checking answers, calculating accuracy, reading statistics, and updating statistics. Separating these tasks into functions makes the code easier to understand and maintain.

### `test_project.py`

This file contains tests that use pytest to check individual functions. These tests help verify that important calculations and answer comparisons are behave as expected.

### `requirements.txt`

This file lists any external Python packages required by the project. The application uses Python's standard library for its main features so no additional installment are required. 

### `Flashcard.csv`

This file stores the subject, question, and answer for each flashcard. It is created when the user saves their first flashcard.

### `statistics.txt`

This file stores the user's accumulated quiz statistics so that performance information remains available after the program closes.

## Design Choices

I chose CSV to store flashcards because the data naturally fits into rows and columns. Python's built-in `csv` module provides methods for reading and writing dictionaries, which make accessing flashcard file more easily. 

I used the `random` module to select questions during quizzes. This helps prevent users from memorising the order of the flashcards instead of remembering the answers and keeping the randomness of the questions. 

I chose a command-line interface because it provides a straightforward way to navigate the program and type in user's commands. It also allowed me to focus on implementing the flashcard features, handling input, and saving data.

## How to Run

Open a terminal in the project folder and run

```bash
python project.py
```

To run the tests, use

```bash
python -m pytest test_project.py
```

The program creates its data files as needed. Users can begin by selecting the create flashcard option from the main menu.

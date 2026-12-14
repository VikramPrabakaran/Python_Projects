
import pandas as pd

SCORE_FILE = "scores.csv"


class Question:
    def __init__(self, text, options, answer):
        self.text = text          
        self.options = options    
        self.answer = answer      

    def show(self, number):
        print("\nQ" + str(number) + ". " + self.text)    
        for key, value in self.options.items():          
            print("   " + str(key) + ". " + value)



class Player:
    def __init__(self, name):
        self.name = name
        self.attempts = 0
        self.unique_scores = set()   

    def add_attempt(self, score):
        self.attempts += 1
        self.unique_scores.add(score)



class ScoreBoard:
    def __init__(self):
        try:
            self.table = pd.read_csv(SCORE_FILE)
        except (FileNotFoundError, pd.errors.EmptyDataError):
            self.table = pd.DataFrame(columns=["name", "score", "percent"])

    def add(self, name, score, percent):
        new_row = pd.DataFrame(
            {"name": [name], "score": [score], "percent": [percent]}
        )
        if self.table.empty:
            self.table = new_row
        else:
            self.table = pd.concat([self.table, new_row], ignore_index=True)
        self.table.to_csv(SCORE_FILE, index=False)

    def show(self):
        if self.table.empty:
            print("\nNo scores yet. Play the quiz first!")
            return
        top = self.table.sort_values("score", ascending=False).head(5)
        print("\n----- TOP 5 SCORES -----")
        print(top.to_string(index=False))
        print("Average score:", round(self.table["score"].mean(), 1))



class Quiz:
    def __init__(self, questions):
        self.questions = questions            
        self.valid_choices = {1, 2, 3, 4}     
        self.score = 0
        # lambda functions = small one-line functions
        self.check = lambda choice, answer: choice == answer
        self.to_percent = lambda score, total: (score / total) * 100

    def get_choice(self):
        while True:                                      
            try:
                choice = int(input("Your answer (1-4): ").strip())
                if choice in self.valid_choices:
                    return choice
                print("Enter a number from 1 to 4.")
            except ValueError:                            
                print("Invalid! Enter a number.")

    def ask(self, number, question):
        question.show(number)
        choice = self.get_choice()
        if self.check(choice, question.answer):
            print("Correct!")
            self.score += 1
        else:
            right = question.options[question.answer]
            print("Wrong! The answer is: " + right)

    def play(self):
        self.score = 0
        for number, question in self.questions.items():
            self.ask(number, question)
        return self.score

    def grade(self, percent):
        match percent:                                    
            case p if p >= 80:
                return "Excellent!"
            case p if p >= 50:
                return "Good job!"
            case _:
                return "Keep practising!"

    def show_result(self):
        total = len(self.questions)
        wrong = total - self.score
        percent = round(float(self.to_percent(self.score, total)))
        print("\n" + "=" * 30)
        print("FINAL RESULT".center(30))
        print("=" * 30)
        print("Total Questions :", total)
        print("Correct Answers :", self.score)
        print("Wrong Answers   :", wrong)
        print("Score           : " + str(percent) + "%")
        print(self.grade(percent))
        print("=" * 30)
        return percent

    def answer_key(self):
        print("\n----- ANSWER KEY -----")
        for number, question in self.questions.items():      
            print("Q" + str(number) + ". " + question.text)
            for key, value in question.options.items():      
                mark = "  <-- correct" if key == question.answer else ""
                print("   " + str(key) + ". " + value + mark)



def build_questions():
    return {
        1: Question("Which keyword defines a function?",
                    {1: "func", 2: "def", 3: "define", 4: "function"}, 2),
        2: Question("Which data type stores key-value pairs?",
                    {1: "List", 2: "Tuple", 3: "Dictionary", 4: "Set"}, 3),
        3: Question("What is the output of len('Python')?",
                    {1: "5", 2: "6", 3: "7", 4: "Error"}, 2),
        4: Question("Which symbol is used for comments?",
                    {1: "//", 2: "/*", 3: "#", 4: "--"}, 3),
        5: Question("Which loop repeats a fixed number of times?",
                    {1: "for", 2: "if", 3: "try", 4: "def"}, 1),
    }



def main():
    name = input("Your name: ").strip().title()
    player = Player(name)                  
    quiz = Quiz(build_questions())
    board = ScoreBoard()

    while True:
        print("\n===== QUIZ MENU =====")
        print("1. Start quiz")
        print("2. View top scores")
        print("3. Exit")
        choice = input("Choose (1-3): ").strip()

        match choice:
            case "1":
                score = quiz.play()
                percent = quiz.show_result()
                quiz.answer_key()
                player.add_attempt(score)
                board.add(player.name, score, percent)
            case "2":
                board.show()
            case "3":
                print("Thanks for playing, " + player.name + "!")
                print("Attempts:", player.attempts,
                      "| Different scores:", len(player.unique_scores))
                break
            case _:
                print("Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
from question_model import Question, QuestionSelector
from data import quiz_data

QUESTIONS_PER_ROUND = 10

TRUE_ANSWERS = {"true", "t", "yes", "y", "1"}
FALSE_ANSWERS = {"false", "f", "no", "n", "0"}


class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0
        self.score = 0
        self.question_list = question_list

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"{current_question.code}: {current_question.text}\nYour answer: ")
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        if self.is_correct(user_answer, correct_answer):
            self.score += 1
            print("✅ You got it right!")
        else:
            print("❌ That's wrong.")
        print(f"The correct answer was: {correct_answer}.")
        print(f"Your current score is: {self.score}/{self.question_number}.\n")

    @staticmethod
    def is_correct(user_answer, correct_answer):
        answer = user_answer.strip().lower()
        correct = correct_answer.strip().lower()

        if answer in TRUE_ANSWERS:
            answer = "true"
        elif answer in FALSE_ANSWERS:
            answer = "false"

        return answer == correct


def main():
    question_bank = [Question(q["question"], q["answer"]) for q in quiz_data]
    random_questions = QuestionSelector.get_random_questions(question_bank, QUESTIONS_PER_ROUND)
    quiz = QuizBrain(random_questions)

    while quiz.still_has_questions():
        quiz.next_question()

    print("🎉 You've completed the quiz!")
    print(f"Your final score is: {quiz.score}/{quiz.question_number}.")


if __name__ == "__main__":
    main()

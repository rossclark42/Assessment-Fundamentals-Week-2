from datetime import date


class Trainee:
    def __init__(self, name: str, email: str, date_of_birth: date) -> None:
        if isinstance(name, str):
            self.name = name
        else:
            raise TypeError("Name must be of type String")
        if isinstance(email, str):
            self.email = email
        else:
            raise TypeError("Email must be of type String")
        if isinstance(date_of_birth, date):
            self.date_of_birth = date_of_birth
        else:
            raise TypeError("Date of birth must be of type Date")
        self.assessments = []

    def get_age(self) -> int:
        current_age = date.today()
        age = current_age.year - self.date_of_birth.year
        if (current_age.month, current_age.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1
        return age

    def add_assessment(self, assessment: Assessment) -> None:
        if not isinstance(assessment, Assessment):
            raise TypeError("Can only pass Assessment objects into list")
        self.assessments.append(assessment)

    def get_assessment(self, name: str) -> Assessment | None:
        for assessment in self.assessments:
            if assessment.name == name:
                return assessment
        return None

    def get_assessment_of_type(self, type: str) -> list[Assessment]:
        assessments_of_type = []
        for assessment in self.assessments:
            if assessment.type == type:
                assessments_of_type.append(assessment)
        return assessments_of_type


class Assessment:
    def __init__(self, name: str, type: str, score: float) -> None:
        if isinstance(name, str):
            self.name = name
        else:
            raise TypeError("Name must be of type String")
        if isinstance(type, str):
            if type.lower() not in ['multiple-choice', 'technical', 'presentation']:
                raise ValueError("Invalid assessment type")
            self.type = type
        else:
            raise TypeError("Type must be of type String")
        if isinstance(score, (int, float)):
            if score <= 100 and score >= 0:
                self.score = score
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")


class MultipleChoiceAssessment(Assessment):
    def __init__(self, name: str, score: float) -> None:
        set_type = "multiple-choice"
        if isinstance(score, (int, float)):
            if score <= 100 and score >= 0:
                super().__init__(name, set_type, score)
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")

    def calculate_score(self) -> float:
        return self.score * 0.7


class TechnicalAssessment(Assessment):
    def __init__(self, name: str, score: float) -> None:
        set_type = "technical"
        super().__init__(name, set_type, score)

    def calculate_score(self) -> float:
        return self.score


class PresentationAssessment(Assessment):
    def __init__(self, name: str, score: float) -> None:
        set_type = "presentation"
        if isinstance(score, (int, float)):
            if score <= 100 and score >= 0:
                super().__init__(name, set_type, score)
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")

    def calculate_score(self) -> float:
        return self.score * 0.6


class Question:

    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        if not isinstance(question, str):
            raise TypeError("Question must be of type string")
        if not isinstance(chosen_answer, str):
            if chosen_answer is None:
                chosen_answer = str(chosen_answer)
            else:
                raise TypeError("Chosen answer must be of type string")
        if not isinstance(correct_answer, str):
            raise TypeError("Correct answer must be of type string")

        self.question = question
        self.chosen_answer = chosen_answer
        self.correct_answer = correct_answer


class Quiz:

    def __init__(self, questions: list[Question], name: str, type: str):
        if len(questions) <= 100 and len(questions) >= 0:
            self.questions = questions
        else:
            raise ValueError("Quiz can only have between 0 - 100 questions")
        self.name = name
        self.type = type


class Marking:
    def __init__(self, quiz: Quiz) -> None:
        self._quiz = quiz

    def mark(self):
        total_questions = len(self._quiz.questions)
        correct = 0
        for question in self._quiz.questions:
            if question.chosen_answer.strip().lower() == question.correct_answer.strip().lower():
                correct += 1
        return round((correct / total_questions) * 100) if total_questions > 0 else 0

    def generate_assessment(self) -> Assessment:
        score = self.mark()
        if self._quiz.type == "multiple-choice":
            return MultipleChoiceAssessment(self._quiz.name, score)
        if self._quiz.type == "technical":
            return TechnicalAssessment(self._quiz.name, score)
        if self._quiz.type == "presentation":
            return PresentationAssessment(self._quiz.name, score)


if __name__ == "__main__":
    # Example questions and quiz
    questions = [
        Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
        Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
        Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
        Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
        Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
    ]
    quiz = Quiz(questions, "Maths Quiz", "multiple-choice")

    # Add an implementation for the Marking class below to test your code

    marked_quiz = Marking(quiz)
    gen_quiz = Marking.generate_assessment(marked_quiz)
    print(gen_quiz.score)
    print(MultipleChoiceAssessment.calculate_score(gen_quiz))

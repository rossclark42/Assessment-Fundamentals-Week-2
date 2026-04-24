"""Task three for the sigma labs technical assessment, 
adding marking functionality and quiz/question objects"""
from datetime import date


class Trainee:
    """Trainee Class creates a trainee object with inputs name, email, dob"""

    def __init__(self, name: str, email: str, date_of_birth: date) -> None:
        """Initializing the trainee object"""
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
        """A method which returns the age of the trainee"""
        current_age = date.today()
        age = current_age.year - self.date_of_birth.year
        if ((current_age.month, current_age.day) <
                (self.date_of_birth.month, self.date_of_birth.day)):
            age -= 1
        return age

    def add_assessment(self, assessment: Assessment) -> None:
        """A method which adds a passed assessment object into the assessments list"""
        if not isinstance(assessment, Assessment):
            raise TypeError("Can only pass Assessment objects into list")
        self.assessments.append(assessment)

    def get_assessment(self, name: str) -> Assessment | None:
        """A method which returns the assessment object which matches the given name"""
        for assessment in self.assessments:
            if assessment.name == name:
                return assessment
        return None

    def get_assessment_of_type(self, assessment_type: str) -> list[Assessment]:
        """A method which returns all the assessment objects
        which matches the given assessment type"""
        assessments_of_type = []
        for assessment in self.assessments:
            if assessment.type == assessment_type:
                assessments_of_type.append(assessment)
        return assessments_of_type


class Assessment:
    """Assessment class creates an assessment object with inputs name, type, score"""

    def __init__(self, name: str, assessment_type: str, score: float) -> None:
        """Initializing the assessment object"""
        if isinstance(name, str):
            self.name = name
        else:
            raise TypeError("Name must be of type String")
        if isinstance(assessment_type, str):
            if assessment_type.lower() not in ['multiple-choice', 'technical', 'presentation']:
                raise ValueError("Invalid assessment type")
            self.type = assessment_type
        else:
            raise TypeError("Type must be of type String")
        if isinstance(score, (int, float)):
            if 0 <= score <= 100:
                self.score = score
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")


class MultipleChoiceAssessment(Assessment):
    """Assessment subclass which creates objects of assessment which are multiple choice"""

    def __init__(self, name: str, score: float) -> None:
        """Initializing the multiple choice assessment object, using assessment properties"""
        set_type = "multiple-choice"
        if isinstance(score, (int, float)):
            if 0 <= score <= 100:
                super().__init__(name, set_type, score)
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")

    def calculate_score(self) -> float:
        """Returns an adjusted score value based on assessment weighting"""
        return self.score * 0.7


class TechnicalAssessment(Assessment):
    """Assessment subclass which creates objects of assessment which are technical"""

    def __init__(self, name: str, score: float) -> None:
        """Initializing the technical assessment object, using assessment properties"""
        set_type = "technical"
        super().__init__(name, set_type, score)

    def calculate_score(self) -> float:
        """Returns an adjusted score value based on assessment 
        weighting (no adjustment needed for technical)"""
        return self.score


class PresentationAssessment(Assessment):
    """Assessment subclass which creates objects of assessment which are presentations"""

    def __init__(self, name: str, score: float) -> None:
        """Initializing the presentation assessment object, using assessment properties"""
        set_type = "presentation"
        if isinstance(score, (int, float)):
            if 0 <= score <= 100:
                super().__init__(name, set_type, score)
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")

    def calculate_score(self) -> float:
        """Returns an adjusted score value based on assessment weighting"""
        return self.score * 0.6


class Question:
    """Question class which creates a question object with the inputs 
    question, chosen answer, correct answer"""

    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        """Initializing the question object"""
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
    """Quiz class which creates a quiz object from the inputs questions, name, type"""

    def __init__(self, questions: list[Question], name: str, assessment_type: str):
        """Initializing the quiz object"""
        if len(questions) <= 100 and len(questions) >= 0:
            self.questions = questions
        else:
            raise ValueError("Quiz can only have between 0 - 100 questions")
        self.name = name
        self.type = assessment_type


class Marking:
    """Marking class which creates a marking object from the input quiz"""

    def __init__(self, quiz: Quiz) -> None:
        """Initializing the marking object"""
        self._quiz = quiz

    def mark(self):
        """A method which returns the mark of a quiz object"""
        total_questions = len(self._quiz.questions)
        correct = 0
        for question in self._quiz.questions:
            if question.chosen_answer.strip().lower() == question.correct_answer.strip().lower():
                correct += 1
        return round((correct / total_questions) * 100) if total_questions > 0 else 0

    def generate_assessment(self) -> Assessment:
        """A method which calls upon mark to output an assessment object of correct type"""
        score = self.mark()
        if self._quiz.type == "multiple-choice":
            return MultipleChoiceAssessment(self._quiz.name, score)
        if self._quiz.type == "technical":
            return TechnicalAssessment(self._quiz.name, score)
        if self._quiz.type == "presentation":
            return PresentationAssessment(self._quiz.name, score)


# if __name__ == "__main__":
    # Example questions and quiz
#    questions = [
#        Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
#        Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
#        Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
#        Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
#        Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
#    ]
#    quiz = Quiz(questions, "Maths Quiz", "multiple-choice")

    # Add an implementation for the Marking class below to test your code

#    marked_quiz = Marking(quiz)
#    gen_quiz = Marking.generate_assessment(marked_quiz)
#    print(gen_quiz.score)
#    print(MultipleChoiceAssessment.calculate_score(gen_quiz))

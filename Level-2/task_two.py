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
        type_ = "multiple-choice"
        if isinstance(score, (int, float)):
            if score <= 100 and score >= 0:
                super().__init__(name, type_, score)
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")

    def calculate_score(self) -> float:
        return self.score * 0.7


class TechnicalAssessment(Assessment):
    def __init__(self, name: str, score: float) -> None:
        type_ = "technical"
        super().__init__(name, type_, score)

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


if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(MultipleChoiceAssessment(
        "Python Basics", 90.1))
    trainee.add_assessment(TechnicalAssessment(
        "Python Data Structures", 67.4))
    trainee.add_assessment(MultipleChoiceAssessment("Python OOP", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))

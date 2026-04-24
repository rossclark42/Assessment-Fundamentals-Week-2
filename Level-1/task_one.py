"""Task one for the sigma labs technical assessment, creating trainee and assessment objects"""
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
        if isinstance(score, float):
            if 0 <= score <= 100:
                self.score = score
            else:
                raise ValueError("Score value must be between 0-100")
        else:
            raise ValueError("Score must be of type float")


if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(Assessment(
        "Python Basics", "multiple-choice", 90.1))
    trainee.add_assessment(Assessment(
        "Python Data Structures", "technical", 67.4))
    trainee.add_assessment(Assessment("Python OOP", "multiple-choice", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))

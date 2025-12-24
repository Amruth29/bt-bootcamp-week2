class Question:
    def __init__(self, text, category, topic):
        self.text = text
        self.category = category
        self.topic = topic


class Exam:
    def __init__(self):
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def total_questions(self):
        return len(self.questions)

    def questions_by_topic(self, topic):
        return [q.text for q in self.questions if q.topic == topic]

    def questions_by_topic_and_category(self, topic, category):
        return [
            q.text for q in self.questions
            if q.topic == topic and q.category == category
        ]


# Sample usage
exam = Exam()
exam.add_question(Question("What is Python?", "Programming", "Python"))
exam.add_question(Question("Explain OOP", "Programming", "Python"))
exam.add_question(Question("What is HTML?", "Web", "Frontend"))

print("Total Questions:", exam.total_questions())
print("Python Topic:", exam.questions_by_topic("Python"))
print("Python + Programming:", exam.questions_by_topic_and_category("Python", "Programming"))

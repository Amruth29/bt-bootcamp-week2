class ResultFinder:
    """
    Properties of the fields of this class
    """
    def __init__(self):
        self.marks1 = 0
        self.marks2 = 0
        self.marks3 = 0

    """
    Method to display marks obtained
    """
    def display_marks(self):
        print("Marks 1 =", self.marks1)
        print("Marks 2 =", self.marks2)
        print("Marks 3 =", self.marks3)

    """
    Method to get the total of the marks in subjects
    """
    def get_total(self):
        return self.marks1 + self.marks2 + self.marks3

    """
    Method to calculate the average of the marks
    """
    def get_average(self):
        return self.get_total() / 3

    """
    Method to get the result for the marks given
    """
    def get_result(self):
        if self.marks1 >= 35 and self.marks2 >= 35 and self.marks3 >= 35:
            return "PASS"
        else:
            return "FAIL"

class College:
    def __init__(self, students):
        self.students = students
    def __contains__(self, name):
        return name in self.students
c1= College(["amit", "sachin", "dinesh"])
print("amit" in c1)
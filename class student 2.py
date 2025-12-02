class student:
    grade = 5
    name = "ifty"

    def introduction(self):
        print("Hi I am a student")


    def details(self):
        print("My name is ", self.name)
        print("I study in grade ", self.grade)

ifty = student()
ifty.introduction()
ifty.details()
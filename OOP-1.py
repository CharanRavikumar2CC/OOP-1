class Student:
    def get_data(self):
        self.name = input("Enter name: ")
        self.marks = int(input("Enter marks: "))

    def show_data(self):
        print("Name =", self.name)
        print("Marks =", self.marks)

obj = Student()

obj.get_data()
obj.show_data()
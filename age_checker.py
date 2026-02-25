#age checker claas
class AgeChecker:
    def __init__(self, age):
        self.age = age

    def is_adult(self):
        return self.age >= 18

    def is_child(self):
        return self.age < 18    
# Example usage
#capture user input for age
age_input = int(input("Please enter your age: "))
age_checker = AgeChecker(age_input)
if age_checker.is_adult():
    print("You are an adult.")
else:
    print("You are a child.")
    

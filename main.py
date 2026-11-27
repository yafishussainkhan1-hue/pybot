import math

class Pybot:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Hello! My name is", self.name)

    def chat(self):

        while True:
            question = input("How can I help you today? ")

            if question == "hello":
                print("Hello")

            elif question == "how are you":
                print("I'm fine")

            elif question == "what's your name":
                print("Hello! My name is Pybot", self.name)

            elif question == "who made you":
                print("Yafis Hussain Khan")

            elif question == "Calculate":
                calc = Calculator()

                print("\nChoose an operation")
                print("1. Addition")
                print("2. Subtraction")
                print("3. Multiplication")
                print("4. Division")
                print("5. Power")
                print("6. Average")
                print("7. Square Root")

                operation = input("Enter your choice: ")

                if operation == "1":
                    print("Answer:", calc.add())

                elif operation == "2":
                    print("Answer:", calc.subtract())

                elif operation == "3":
                    print("Answer:", calc.multiply())

                elif operation == "4":
                    print("Answer:", calc.division())

                elif operation == "5":
                    print("Answer:", calc.power())

                elif operation == "6":
                    print("Answer:", calc.average())

                elif operation == "7":
                    print("Answer:", calc.square_root())

                else:
                    print("Invalid operation")

            elif question == "bye":
                print("Bye! Take care")
                break

            else:
                print("I don't understand, sorry")


class Calculator:
    def __init__(self):
        self.num1 = float(input("Enter The First Number: "))
        self.num2 = float(input("Enter The Second Number: "))

    def add(self):
        add = self.num1 + self.num2
        return add

    def subtract(self):
        sub = self.num1 - self.num2
        return sub

    def multiply(self):
        multiply = self.num1 * self.num2
        return multiply

    def division(self):
        if self.num2 == 0:
            print("Cannot divide by 0")
        else:
            division = self.num1 / self.num2
            return division

    def power(self):
        power = self.num1 ** self.num2
        return power

    def average(self):
        average = (self.num1 + self.num2) / 2
        return average

    def square_root(self):
        if self.num1 < 0:
            print("Cannot calculate the square root")
        else:
            result = math.sqrt(self.num1)
            return result


bot = Pybot("Minsa")
bot.introduce()
bot.chat()

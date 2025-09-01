# Defining a class
class Smartphone:
    model = "gionee"  # Attribute
    color = "blue"
    year = 2012
    # Method
    def call(self):
        print("I am making call")
    
    def message(self):
        print("I am sending message")
        
    def settings(self):
        print("I setting preferences")
# Constructors
    def __init__(self, color, model):
        self.color = color    # Instance variable
        self.model = model    # Instance variable
# Creating objects with unique attributes
phone1 = Smartphone("blue", "Gionee")
phone2 = Smartphone("red", "Itel")

print(phone1.color)  # Output: blue
print(phone2.model)  # Output: SUV
# Inheritance
class Phone(Tecno):
    pass

phone = Phone(yellow)
print(Phone.color)  # Output: 4

# Activity2
# polymorphism
class Car:
    def move(self):
        return "Driving"

class Plane:
    def speak(self):
        return "Flying"

# Polymorphism in action
for vehicle in [Car(), Plane()]:
    print(vehicle.move())

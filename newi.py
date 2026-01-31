"""
def greetfunk(john):
    print(f"\n Hello {john} ,How are you...!")

name = input("Your name please: ") 
greetfunk(name)   """

class mynewclass :
    def __init__(self, name, number):
        self.name  = name
        self.number = number 

    def mydetails(self):
        print(f"Ur name is {self.name} and number is {self.number}")

myclass1 = mynewclass("Marwa", "0686561714")    
myclass1.mydetails()
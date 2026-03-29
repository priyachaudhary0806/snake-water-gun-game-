# init is a special method which is first run as soon as the object is created 
# dunder methods are methods which starts with __ and it is automatically called
class employee:
    language ="python"
    salary= 120000
    def __init__(self, name , salary , language  ):
        self.name = name 
        self.salary = salary 
        self.language = language 
        print(" i am creatig  an object")
        
    def getInfo(self):
       print(f"the language is {self.language}. the salary is {self.salary}")    
               
    @staticmethod
    def greet():
       print("good morning")
harry = employee("Harry", 1300000 , " javascript ")
# harry.name="harry"
print(harry.name , harry.salary , harry.language)
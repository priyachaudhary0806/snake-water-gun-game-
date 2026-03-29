# when object is  not passed as argument then static method is use so that it can clarify that it doesnt take self 
class employee:
    language ="python"
    salary= 120000
    def getInfo(self):
       print(f"the language is {self.language}. the salary is {self.salary}")    
               
    @staticmethod
    def greet():
       print("good morning")
harry = employee()
harry.greet()
harry.getInfo()
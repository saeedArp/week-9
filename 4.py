class employee :
    def __init__(self,id,name,salary):
        self.id = id
        self.name = name
        self.salary = salary
    def calculate_salary (self):
        tax = self.salary * 0.10
        return self.salary - tax

id =int( input("enter your id ::"))
name = input("enter your name ::")
salary = float(input("enter your salary :: "))

emp = employee(id,name,salary)

print(f"id :: {emp.id}")
print(f"name :: {emp.name}")
print(f"salary - tax :: {emp.calculate_salary()}")
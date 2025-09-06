class Employees:
    def __init__(self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
    def __repr__(self):
        return f"Employee's name is {self.first} {self.last} and pay is {self.pay}"
    def get_emp(self):
        return __repr__(self) # type: ignore
    
    
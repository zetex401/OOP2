class Programmer:
    def __init__(self, name, position):
        self.name = name
        self.hours = 0
        self.salary = 0
        self.rate = {"Junior": 10, "Middle": 15, "Senior": 20}[position]

    def work(self, time):
        self.hours += time
        self.salary += self.rate * time

    def rise(self):
        self.rate += 5 if self.rate < 20 else 1

    def info(self):
        return f"{self.name} {self.hours}ч. {self.salary}тгр."

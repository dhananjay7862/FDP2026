class Person:
	def __init__(self,name,dept):
		self.name=name
		self.dept=dept
	def get_details(self):
		return f"Name:{self.name} - Department:{self.dept}"

p=Person("Dhananjay","CS")
print(p.get_details())
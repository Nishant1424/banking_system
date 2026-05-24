
class Students:
	def __init__(self,name,roll_no,marks:list):
		self.name = name
		self.roll_no = roll_no
		self.marks = marks
	def total(self):
		return sum(self.marks)
	def percentage(self):
		return round(self.total()/300*100,2)
	def grade(self):
		percent = self.percentage()
		if percent > 90:
			return 'A'
		elif percent > 75:
			return 'B'
		elif percent>60:
			return 'C'
		else:
			return 'F'
	def display(self):
		print(f"Student Name: {self.name}\nTotal Mark Secured(out of 300): {self.total()}\nPercentage: {self.percentage()}%\nGrade: {self.grade()}")
s1 = Students('Nishant',101,[80,79,92])
s2 = Students("Sayan", 102, [92, 88, 95])
s3 = Students("Ganesh", 103, [70, 65, 72])

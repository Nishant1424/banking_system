class BankAccount:
	bank_account_list = []
	def __init__(self,name,balance,isPremium = False):
		if balance>=200:
			self.name = name
			self.account_no = len(self.bank_account_list)+1
			self.balance = balance
			self.isPremium = isPremium
			self.history = []
			self.bank_account_list.append(self)
		else:
			print("You have to deposit 200 or greater in order to create account")

	def deposit(self):
		depo_amount = int(input("Enter the amount to be deposited: "))
		self.balance+=depo_amount
	def checkHistory(self):
		for history in self.history:
			print(history)
	def transfer(self,account,amount):
		receiver = None
		for acc in self.bank_account_list:
			if account == acc.account_no:
				receiver = acc
				if amount<=self.balance-200:
					if receiver.isPremium:
						if receiver.loan_amount>0:
							receiver.balance+=amount
							self.balance-=amount
							receiver.history.append({
								"Function":"Receive",
								"Amount":amount,
								"From":self.name
							})
							self.history.append({
								"Function":"Send",
								"Amount":amount,
								"To":receiver.name
							})
				else:
					print("You have insufficient balance!")
		if receiver == None:
			print("No account found")
	def withdrawl(self,amount):
		if amount<self.balance-200:
			self.balance-=amount
			print(f"Withdrawn: {amount}")
		else:
			print("You have to keep your balance above 200 otherwise some amount will be taken from your account as penalty!")
	def check_balance(self):
		print(f"Your available balance: {self.balance}")
	def display(self):
		print(f"Name: {self.name}\nAccount_no: {self.account_no}\nAvailable_balance: {self.balance}")

class PremiumAccount(BankAccount):
	credit_limit = 5000
	def __init__(self, name, balance):
		self.loan_amount = 0
		self.isPremium = True
		super().__init__(name, balance)
	def withdrawl(self,amount):
		if amount <= self.balance:
			self.balance-=amount
			print(f"Withdrawn: {amount}")
		elif amount <= self.credit_limit+self.balance:
			self.loan_amount += amount-self.balance
			self.balance=0
		else:
			print("You are exceeding you creadit limit + balance!")
	def display(self):
		super().display()
		print(f"Loan amount: {self.loan_amount}")
	def transfer(self, account, amount):
		receiver = None
		for acc in self.bank_account_list:
			if account == acc.account_no:
				receiver = acc
				if amount<=self.balance:
					receiver.balance+=amount
					self.balance-=amount
					receiver.history.append({
						"Function":"Receive",
						"Amount":amount,
						"From":self.name
					})
					self.history.append({
						"Function":"Send",
						"Amount":amount,
						"To":receiver.name
					})
				elif amount <= self.credit_limit+self.balance:
					self.loan_amount += amount-self.balance
					self.balance=0
					receiver.balance+=amount
					receiver.history.append({
						"Function":"Receive",
						"Amount":amount,
						"From":self.name
					})
					self.history.append({
						"Function":'Send',
						"Amount":amount,
						"To":receiver.name,
						"Loan amount":self.loan_amount
					})
				else:
					print("You are exceeding you creadit limit + balance!")
		if receiver == None:
			print("No account found")

p1 = BankAccount('Sayan',2000)
p2 = PremiumAccount('Nishant',3000)

p1 = BankAccount('Sayan', 2000)
p2 = PremiumAccount('Nishant', 300)

p2.transfer(1, 700)  # credit use hoga
p1.checkHistory()
p2.checkHistory()
p2.display()
class BankAccount:
  __bank_account_list = []
  def __init__(self,name,balance:int):
    self.name = name
    self.balance = balance
    self.account_no = len(self.__bank_account_list)+1
    self.history = []
    self.__bank_account_list.append(self)

  def withdrawl(self):
    withdrawl_amount = int(input("Enter the amount you want to take: "))
    if withdrawl_amount<=self.balance:
      self.balance-=withdrawl_amount
      self.history.append({
        'Action':'Withdraw',
        'Amount':withdrawl_amount,
        'Available Balance':self.balance
      })
    else:
      print('You are taking more than you have!')
  
  def checkHsitory(self):
    for i,j in enumerate(self.history):
      print(i+1,". ",j)
  def deposit(self):
    deposit_amount = int(input("Enter the amount you want to deposit: "))
    if deposit_amount>0:
      self.balance+=deposit_amount
      self.history.append({
        'Aciton':'Deposit',
        'Amount':deposit_amount,
        'Available Balance':self.balance
      })
    else:
      print('Are you serious man!')
  def transfer(self):
    receiver_account_no = int(input('Enter the account no of receiver: '))
    transfer_amount = int(input("Enter the amount to be transferred: "))
    receiver = False
    for i in self.__bank_account_list:
      if receiver_account_no == i.account_no:
        receiver = i
        if transfer_amount<=self.balance:
          self.balance-=transfer_amount
          if isinstance(receiver,PremiumAccount):
            if transfer_amount>receiver.loan:
              transfer_amount-=receiver.loan
              receiver.loan = 0
              receiver.balance += transfer_amount
            elif transfer_amount==receiver.loan:
              receiver.loan=0
            elif transfer_amount<receiver.loan:
              receiver.loan-=transfer_amount
            else:
              receiver.balance+=transfer_amount
            receiver.history.append({
              'Action':'Receive',
              'Amount':transfer_amount,
              'From':self.name,
              'Available Balance':receiver.balance,
              'Loan Amount':receiver.loan
            })
          else:
            receiver.balance+=transfer_amount      
            receiver.history.append({
              'Action':'Receive',
              'Amount':transfer_amount,
              'From':self.name,
              'Available Balance':receiver.balance
            })        
          self.history.append({
            'Action':'Send',
            'Amount':transfer_amount,
            'To':receiver.name,
            'Available Balance':self.balance
          })
        else:
          print(f"You don't have enough money\nAvail balance: {self.balance}\nAmount to be Transferred: {transfer_amount}")
    if not receiver:
      print("Account no. not found!")
  def display(self):
    print(f"Name: {self.name}\nAccount No.: {self.account_no}\nBalance: {self.balance}")


class PremiumAccount(BankAccount):
  def __init__(self, name, balance):
    super().__init__(name, balance)
    self.loan = 0
  
  def takeLoan(self):
    loan_amount = int(input("Enter the amount of loan you want to take: "))
    self.loan+=loan_amount
    self.history.append({
      'Action':'Loan Taken',
      'Amount':loan_amount,
      'Loan to be cleared':self.loan
    })
  
  def deposit(self):
    deposit_amount = int(input("Enter the amount to be deposited: "))
    if deposit_amount>0 and deposit_amount>self.loan:
      deposit_amount-=self.loan
      self.loan=0
      self.balance+=deposit_amount
    elif deposit_amount==self.loan:
      self.loan=0
    elif deposit_amount<self.loan:
      self.loan-=deposit_amount
    else:
      self.balance+=deposit_amount
    self.history.append({
      'Action':'Deposit',
      'Amount':deposit_amount,
      'Loan to be cleared':self.loan,
      'Available Balance':self.balance
    })

p1 = BankAccount("Sayan", 2000)
p2 = PremiumAccount("Nishant", 500)
p2.takeLoan()    # 300 loan lo
p1.transfer()    # p2 ko 300 bhejo — loan clear ho jaaye
p2.checkHsitory()
p2.display()
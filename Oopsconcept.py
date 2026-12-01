#Encapsulation
class BankAccount:
#class varibales
    total_acc = 0
#constructor and current instance
    def __init__(this,name,balance=0):
        this.name=name
        this.balance=balance
        BankAccount.total_acc+=1
#method
    def deposit(this,amount):
        this.balance+=amount
        return f"{this.name} has {this.balance} this much balance"
    
    def withdraw(this, amount):
        if amount <= this.balance:
            this.balance -= amount
            return f"[Savings] {this.name} withdrew {amount}. Remaining balance: {this.balance}"
        return f"[Savings] {this.name}: Insufficient balance"
    
#creating an obj and calling it 
Myacc1 = BankAccount("rashmika", 50000)
print(Myacc1.name)
print(Myacc1.deposit(500))
print(Myacc1.total_acc)

class SavingAccount(BankAccount):
    def __init__(this, name, balance=0,interest=0):
        super().__init__(name, balance)
        this.interest=interest

    def additional_interest(this):
        interest = this.balance*this.interest
        this.balance+=interest
        return this.balance

    def withdraw(this, amount):
        if amount <= this.balance:
            this.balance -= amount
            return f"[Savings] {this.name} withdrew {amount}. Remaining balance: {this.balance}"
        return f"[Savings] {this.name}: Insufficient balance"

MySavAcc = SavingAccount("April",5000,0.06)

print(MySavAcc.name,"has",MySavAcc.additional_interest())
print(MySavAcc.deposit(500))
print(MySavAcc.total_acc)

#multiple inheritance 
class RewardsProgram:
    def __init__(this,points=0):
        this.points=points
    def addPoints(this, amount):
        this.points=amount//100
        return this.points
#child class
class PremiumAccount(BankAccount,RewardsProgram):
    def __init__(this, name, balance=0,points=0):
        BankAccount.__init__(this,name, balance)
        RewardsProgram.__init__(this,points)
    def deposit_with_rewards(this,amount):
        this.deposit(amount)
        this.addPoints(amount)
        return f"Balance: {this.balance}, Points: {this.points}"

    def withdraw(this, amount):
        if amount <= this.balance:
            this.balance -= amount
            return f"[Savings] {this.name} withdrew {amount}. Remaining balance: {this.balance}"
        return f"[Savings] {this.name}: Insufficient balance"


PremiumAcc = PremiumAccount("June",7000,10)
print(PremiumAcc.name," ",PremiumAcc.deposit_with_rewards(750))


#polymorphism
print("withdrawl")
accounts = [Myacc1, MySavAcc, PremiumAcc]

for acc in accounts:
    print(acc.withdraw(1000))

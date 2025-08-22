** start of main.py **

class Category:
    def __init__(self, name):
        self.ledger = []
        self.name = name
 
    
    def __str__(self):
        stars = '*' * ((30 - len(self.name))//2)
        title_line =  stars + str(self.name) + stars
        if len(title_line) < 30:
            title_line +='*'

        body= ''

        for obj in self.ledger:
            desc = obj['description'][:23]
            amount = f"{obj['amount']:.2f}"[:7]
            body += desc + ' '*(30 - len(desc)-len(amount))
            body += amount + '\n'
        
        return  title_line +'\n' + body + f'Total: {self.get_balance():.2f}'

    def deposit(self, amount, desc=''):
        self.ledger.append(
            {'amount': amount,
            'description': desc})
    def withdraw(self, amount, desc=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': amount*-1,
        'description': desc})
            return True
        return False

    def get_balance(self):
        balance = 0
        for obj in self.ledger:
            balance += obj['amount']
        return balance

    def transfer(self, amount, destination):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {destination.name}')
            destination.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()


def create_spend_chart(categories):
    table = {}

    total_spend = 0
    for category in categories:
        table[category.name] = 0
        for spend in category.ledger:
            if spend['amount'] < 0:
                table[category.name] -= spend['amount']
                
        total_spend+= table[category.name]
   

    for category in categories:
        table[category.name]=(table[category.name]*10 // total_spend)
        print(table[category.name])
    
    
 
    string = 'Percentage spent by category\n'
    for i in range(10,-1, -1):
        string += f'{i*10:>3}| '
        for category in categories:

            if table[category.name] >= i:
                string +='o  '
            else:
                string+=' '*3
        string+='\n'
    string+= ' '*4+'-'
    for _ in table:
        string+='-'*3
    keys = list(table.keys())
    string+='\n'
  

    for y in range(max(len(w) for w in keys)):
        string+=' '*5
        for w in keys:
            if y < len(w):
                string += w[y]+' '*2
            else:
                string += ' '*3
            
        string +='\n'
        
        

    return string.rstrip('\n')



food = Category('food')

food.deposit(100, 'testujemy')
food.withdraw(41, 'siema')
clothes = Category('clothes')
clothes.deposit(100)
clothes.withdraw(59, 'halo')


print(create_spend_chart([food, clothes]))

** end of main.py **


from functools import reduce

# Global variable to track total transactions
total_transactions = 0

class BankAccount:
    # Class variable for bank name
    bank_name = "Python Bank"
    
    def __init__(self, name, initial_balance=0):
        self.name = name
        self._balance = initial_balance  # Using underscore for "protected" attribute
        self.transaction_history = []
        print(f"✓ Account created for {self.name} with initial balance: ${initial_balance:.2f}")
    
    def deposit(self, amount):
        """Deposit money into the account"""
        global total_transactions
        
        if amount > 0:
            self._balance += amount
            total_transactions += 1
            self.transaction_history.append(f"Deposited: ${amount:.2f}")
            print(f"✓ {self.name} deposited: ${amount:.2f}")
            return True
        else:
            print("❌ Deposit amount must be positive!")
            return False
    
    def withdraw(self, amount):
        """Withdraw money from the account with fee calculation"""
        global total_transactions
        
        def can_withdraw(amount_to_withdraw):
            """Inner function to check if withdrawal is possible"""
            transaction_fee = self.calculate_transaction_fee(amount_to_withdraw)
            total_deduction = amount_to_withdraw + transaction_fee
            return self._balance >= total_deduction
        
        if amount <= 0:
            print("❌ Withdrawal amount must be positive!")
            return False
        
        if can_withdraw(amount):
            transaction_fee = self.calculate_transaction_fee(amount)
            self._balance -= (amount + transaction_fee)
            total_transactions += 1
            self.transaction_history.append(f"Withdrawn: ${amount:.2f}, Fee: ${transaction_fee:.2f}")
            print(f"✓ {self.name} withdrawn: ${amount:.2f}")
            print(f"  Transaction Fee: ${transaction_fee:.2f}")
            return True
        else:
            transaction_fee = self.calculate_transaction_fee(amount)
            print(f"❌ Insufficient funds! Attempted withdrawal: ${amount:.2f} + fee: ${transaction_fee:.2f}")
            return False
    
    def calculate_transaction_fee(self, amount):
        """Calculate transaction fee using lambda function"""
        # Lambda function for transaction fees (2% of amount)
        fee_calculator = lambda amount: amount * 0.02
        return fee_calculator(amount)
    
    def get_balance(self):
        """Get current balance"""
        return self._balance
    
    def apply_interest(self, interest_function):
        """First-class function: apply interest rate function to balance"""
        print(f"\nApplying interest to {self.name}'s account...")
        old_balance = self._balance
        self._balance = interest_function(self._balance)
        interest_earned = self._balance - old_balance
        self.transaction_history.append(f"Interest applied: ${interest_earned:.2f}")
        print(f"✓ Interest applied: ${interest_earned:.2f}")
        return self._balance
    
    def display_account_info(self):
        """Display account information"""
        print(f"\n{'='*50}")
        print(f"ACCOUNT INFORMATION - {self.bank_name}")
        print(f"{'='*50}")
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: ${self.get_balance():.2f}")
        print(f"Total Transactions: {len(self.transaction_history)}")
        print(f"\nTransaction History:")
        if self.transaction_history:
            for i, transaction in enumerate(self.transaction_history, 1):
                print(f"  {i}. {transaction}")
        else:
            print("  No transactions yet.")
        print(f"{'='*50}")
    
    def __str__(self):
        return f"BankAccount(name='{self.name}', balance=${self._balance:.2f})"

# First-class function examples for interest calculations
def simple_interest_calculator(rate):
    """Returns a function that calculates simple interest"""
    def calculate(balance):
        return balance * (1 + rate)
    return calculate

def compound_interest_calculator(rate, periods=1):
    """Returns a function that calculates compound interest"""
    def calculate(balance):
        return balance * ((1 + rate) ** periods)
    return calculate

# Higher-order function to process multiple accounts
def process_accounts(accounts, processing_function):
    """Apply a processing function to multiple accounts"""
    return [processing_function(account) for account in accounts]

# Lambda functions for different banking operations
transaction_analyzer = lambda transactions: {
    'total': len(transactions),
    'deposits': len([t for t in transactions if 'Deposited' in t]),
    'withdrawals': len([t for t in transactions if 'Withdrawn' in t])
}

balance_filter = lambda accounts, min_balance: list(filter(lambda acc: acc.get_balance() >= min_balance, accounts))

def demonstrate_global_local():
    """Demonstrate global vs local variables"""
    global total_transactions
    
    local_counter = 0
    
    def modify_variables():
        global total_transactions
        nonlocal local_counter
        
        print(f"\nInside function - Before modification:")
        print(f"  Global total_transactions: {total_transactions}")
        print(f"  Local local_counter: {local_counter}")
        
        # Modify both variables
        total_transactions += 1
        local_counter += 1
        
        print(f"Inside function - After modification:")
        print(f"  Global total_transactions: {total_transactions}")
        print(f"  Local local_counter: {local_counter}")
    
    print(f"\nOutside function - Before call:")
    print(f"  Global total_transactions: {total_transactions}")
    print(f"  Local local_counter: {local_counter}")
    
    modify_variables()
    
    print(f"Outside function - After call:")
    print(f"  Global total_transactions: {total_transactions}")
    print(f"  Local local_counter: {local_counter}")

def main():
    """Main demonstration function"""
    global total_transactions
    
    print("🏦 BANKING SYSTEM WITH OOP AND FUNCTIONS")
    print("=" * 60)
    
    # Reset global counter for clean demonstration
    total_transactions = 0
    
    # Create bank accounts
    print("\n1. CREATING BANK ACCOUNTS")
    print("-" * 30)
    alice_account = BankAccount("Alice", 1000)
    bob_account = BankAccount("Bob", 500)
    
    # Demonstrate transactions
    print("\n2. TRANSACTION DEMONSTRATION")
    print("-" * 30)
    
    # Alice's transactions
    alice_account.deposit(500)
    alice_account.withdraw(200)
    alice_account.deposit(300)
    alice_account.withdraw(150)
    
    # Bob's transactions
    bob_account.deposit(200)
    bob_account.withdraw(100)  # This should fail due to insufficient funds
    
    # Demonstrate global vs local variables
    print("\n3. GLOBAL VS LOCAL VARIABLES DEMONSTRATION")
    print("-" * 40)
    demonstrate_global_local()
    
    # First-class function demonstration
    print("\n4. FIRST-CLASS FUNCTIONS - INTEREST APPLICATION")
    print("-" * 45)
    
    # Create interest calculators
    simple_5_percent = simple_interest_calculator(0.05)  # 5% simple interest
    compound_3_percent = compound_interest_calculator(0.03, 1)  # 3% compound interest
    
    # Apply interest to accounts
    alice_account.apply_interest(simple_5_percent)
    bob_account.apply_interest(compound_3_percent)
    
    # Display account information
    print("\n5. ACCOUNT SUMMARY")
    print("-" * 20)
    alice_account.display_account_info()
    bob_account.display_account_info()
    
    # Functional programming demonstrations
    print("\n6. FUNCTIONAL PROGRAMMING FEATURES")
    print("-" * 35)
    
    # Using lambda for transaction analysis
    accounts = [alice_account, bob_account]
    all_transactions = []
    for account in accounts:
        all_transactions.extend(account.transaction_history)
    
    analysis = transaction_analyzer(all_transactions)
    print(f"Transaction Analysis: {analysis}")
    
    # Filter accounts with minimum balance
    min_balance = 600
    wealthy_accounts = balance_filter(accounts, min_balance)
    print(f"Accounts with balance >= ${min_balance}: {[acc.name for acc in wealthy_accounts]}")
    
    # Using map to get all balances
    balances = list(map(lambda acc: acc.get_balance(), accounts))
    print(f"All account balances: {balances}")
    
    # Using reduce to find total bank wealth
    total_wealth = reduce(lambda x, y: x + y, balances)
    print(f"Total bank wealth: ${total_wealth:.2f}")
    
    # Final global statistics
    print(f"\n7. GLOBAL BANK STATISTICS")
    print("-" * 25)
    print(f"Total transactions across all accounts: {total_transactions}")
    print(f"Number of accounts created: {len(accounts)}")
    print(f"Bank name: {BankAccount.bank_name}")

if __name__ == "__main__":
    main()
MIN_BALANCE = 2000
def process_account(name, balance, deposit, withdraw):
  balance += deposit
  if balance - withdraw >= MIN_BALANCE:
    balance -= withdraw
  else:
    print(f"Withdrawal denied! Minimum balance of RS. {MIN_BALANCE} required.")
    return f"Customer: {name}, Updated Balance: Rs. {balance}"


if __name__ == "__main__":
  print(process_account("Ravi", 5000, 1500, 2000))
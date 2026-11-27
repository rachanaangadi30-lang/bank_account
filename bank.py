def process_account(name, balance, deposit, withdraw):
  balance += deposit
  if withdraw <= balance:
    balance -= withdraw
  else:
    print("Insufficient funds for withdrawal.")
  return f"Customer: {name}, Updated Balance: Rs. {balance}"


if __name__ == "__main__":
  print(process_account("Ravi", 5000, 1500, 2000))
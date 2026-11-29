data = [
    (749.17, "Investment Return"),
    (-11.54, "Utilities"),
    (-247.58, "Online Shopping"),
    (981.17, "Investment Return"),
    (-410.65, "Rent"),
    (310.60, "Rent"),
    (-563.70, "Gift"),
    (220.79, "Salary"),
    (-49.85, "Car Maintenance"),
    (308.49, "Salary"),
    (-205.55, "Car Maintenance"),
    (870.64, "Salary"),
    (-881.51, "Utilities"),
    (518.14, "Salary"),
    (-264.66, "Groceries")
]
def print_transactions(transactions):
  for transaction in transactions:
    amount = transaction[0]
    statement = transaction[1]
    print(f"${amount} - {statement}")

def print_summary(transactions):
  deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
  total_deposited = sum(deposits)
  withdrawals = [transaction[0] for transaction in transactions if transaction[0] <= 0]
  total_withdrawn = sum(withdrawals)
  balance = total_deposited + total_withdrawn
  print(total_deposited)
  print(total_withdrawn)
  print(balance)

def analyze_transactions(transactions):
  transactions.sort()
  largest_withdrawal = transactions [0]
  largest_deposit = transactions[-1]
  print(largest_withdrawal)
  print(largest_deposit)
  deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
  if len(deposits)>0:
    total_deposited = sum(deposits)
    average_deposit_value = total_deposited / len(deposits)
  else:
    average_deposit_value = 0
  print(average_deposit_value)
  withdrawals = [transaction[0] for transaction in transactions if transaction[0] <= 0]
  total_withdrawn = sum(withdrawals)
  if len(withdrawals)>0:
    total_withdrawn = sum(withdrawals)
    average_withdrawal_value = total_withdrawn / len(withdrawals)
  else:
    average_withdrawa_value = 0
  print(average_withdrawal_value)

while True:
  choice = input("Choose between the following options: print, analyze or stop")
  if choice == "analyze":
    analyze_transactions(data)
  if choice == "print":
    print_summary(data)
  if choice == "stop":
    break
  

account_balance = 10000 # interger ( whole number)
risk_percent = 0.01 # float ( decimal nu,ber)
pair = "GC1!" # string (text)
is_long = True # boolean (true/false)

print("My trading Account")
print("Balance" , account_balance)
print("pair:" , pair)
print("long trade:" , is_long)

risk_amount = account_balance * risk_percent
print("max risk per trade: $" , risk_amount)

print(f"account : ${account_balance}")
print(f"Risk per trade: ${risk_amount}")
print(f"Trading pair: {pair}")

name = input("what is your name")
print(f"Welcome to trading, {name}!")


entry_price = 3370.0
target_price = 3394.0
stoploss_price = 3368.0

reward = target_price - entry_price
risk = entry_price - stoploss_price
rr_ratio = reward / risk

print(f"Entry: {entry_price}")
print(f"Reward: {reward} tick")
print(f"Risk: {risk} tick")
print(f"R:R ratio: {rr_ratio: .2f}")
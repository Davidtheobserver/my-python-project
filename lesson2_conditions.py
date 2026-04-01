account_balance = 10000 
risk_percent = 0.01
risk_amount = account_balance * risk_percent

entry_price = 3370.0
target_price = 3394.0
stoploss_price = 3368.0

rr_ratio = (target_price - entry_price) / (entry_price - stoploss_price)

print(f"R:R Ratio : {rr_ratio: .2f}")

if rr_ratio >= 2:
    print("✅ R:R is good - VALID SETUP")
else:
    print("❌ R:R too low - SKIP THIS TRADE")
    
print("\n--- Risk level Checker ---")
risk_level = "HIGH-RISK"

if risk_level == "LOW-RISK":
    lots = 1.0
    print(f"LOW RISK: Trading {lots} lot")
elif risk_level == "HALF-RISK":
    lots = 0.5
    print(f"HALF RISK: Trading {lots} lot")
elif risk_level == "HIGH-RISK":
    lots = 0.5
    print(f"HIGH RISK: Trading {lots} lot")
else:
    lots = 0
    print("Unknow risk level - NO TRADE")
    
print("\n--- A+ Setup Checker ---")
rr_ratio = 3.5
confluences = 3
rule_followed = True

if rr_ratio >= 2 and confluences >= 3 and rule_followed == True:
    print("🌟 A+ SETUP - TAKE THE TRADE!")
else:
    print("⛔ NOT A+ SETUP - WAIT")

print("\n--- Session Checker ---")
trade_taken = 1
max_trades = 2
daily_pnl = -200
max_daily_loss = -200

if trade_taken >= max_trades:
    print("🛑 Max trades reached - STOP TRADING")
elif daily_pnl <= max_daily_loss:
    print("🛑 Max daily loss hit - STOP TRADING")
else:
    print("✅ Still within limits - CAN TRADE")
    
    
print("\n--- My Trade Checker ---")

my_entry = float(input("Entry price: "))
my_target = float(input("Target price: "))
my_sl = float(input(" Stoploss price: "))
my_confluences = int(input("Confluences (1-5): "))

my_reward = my_target - my_entry
my_risk = my_entry - my_sl
my_rr = my_reward - my_risk

print(f"\nR:R {my_rr:.2f}")
print(f"confluences: {my_confluences}/5")

if my_rr >= 2 and my_confluences >=3:
    print("🌟 TAKE THE TRADE!")
elif my_rr >= 2 and my_confluences < 3:
    print("⚠️ R:R good but low confluence - WAIT")
elif my_rr < 2 and my_confluences >= 3:
    print("⚠️ Good confluence but R:R too low - WAIT")
else:
    print("⛔ SKIP - Does not meet criteria")
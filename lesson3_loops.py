print("--- Smart R:R Calculator ---")

my_entry = float(input("Entry price: "))
my_target = float(input("Target price: "))
my_sl = float(input("stoploss price: "))
direction = input("Direction (long/short): ").lower()

if direction =="long":
    my_reward = my_target - my_entry
    my_risk = my_entry - my_sl
elif direction == "short":
    my_reward = my_entry - my_target
    my_risk = my_sl - my_entry
else:
    print("invalid direction!")
    my_reward = 0 
    my_risk = 1
    
if my_risk <= 0:
    print("❌ Invalid stoploss for this direction!")
else:
    my_rr = my_reward / my_risk
    print(f"\nDirection: {direction.upper()}")
    print(f"Reward: {my_reward:.2f} ticks")
    print(f"Risk {my_risk:.2f} ticks")
    print(f"R:R: {my_rr:.2f}")

if my_rr >= 2:
    print("✅ VALID SETUP")
else:
    print("❌ R:R too low - SKIP")

print("\n\n--- FOR LOOP ---")

pairs = ["GC1!", "NQM6", "XAUUSD"]

for pair in pairs:
    print(f"Checking pair: {pair}")


print("\n--- Counting trades ---")
for i in range(1, 6):
    print(f"Trade {i}")


print("\n--- Analyzing My Trades ---")


trades = [
    {"date": "2026-03-18", "pair": "GC1!", "pnl": 615,  "status": "Done"},
    {"date": "2026-03-18", "pair": "GC1!", "pnl": 800,  "status": "Done"},
    {"date": "2026-03-19", "pair": "GC1!", "pnl": 550,  "status": "Done"},
    {"date": "2026-03-26", "pair": "NQM6", "pnl": -220, "status": "SL Hit"},
    {"date": "2026-03-26", "pair": "NQM6", "pnl": -260, "status": "SL Hit"},
    {"date": "2026-03-27", "pair": "GC1!", "pnl": -100, "status": "SL Hit"},
]

total_pnl = 0
wins = 0
losses = 0

for trade in trades:
    total_pnl += trade["pnl"]
    if trade["pnl"] > 0:
        wins += 1
        print(f"✅ {trade['date']} {trade['pair']} +${trade['pnl']}")
    else:
        losses += 1
        print(f"❌ {trade['date']} {trade['pair']} -${abs(trade['pnl'])}")

print(f"\n📊 Total Trades: {wins + losses}")
print(f"✅ Wins: {wins}")
print(f"❌ Losses: {losses}")
print(f"📈 Win Rate: {wins/(wins+losses)*100:.1f}%")
print(f"💰 Total P&L: ${total_pnl}")


print("\n--- While Loop: Trade Counter ---")

trades_today = 0
max_trades = 2

while trades_today < max_trades:
    trades_today += 1  # += means add 1 to itself
    print(f"Trade {trades_today} taken")

print(f"Max trades reached — stopping!")
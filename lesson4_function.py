def greet_trader(name) :
    print(f"Welcome back, {name}! Ready to trade?")
    
greet_trader("David")
greet_trader("Lucid")

def calculate_rr(entry, target, stoploss, direction):
    if direction == "long":
        reward = target - entry
        risk = entry - stoploss
    elif direction == "short":
        reward = entry - target
        risk = entry - stoploss
    else:
        return 0
    
    if risk <= 0:
        return 0
    
    return round(reward / risk , 2)

rr1 = calculate_rr(3370, 3394, 3358, "long")
rr2 = calculate_rr(24500, 24480, 24510, "short")
print(f"\nGC1 Long R:R: {rr1}")
print(f"NQM6 Short R:R: {rr2}")

def analyze_trade(entry, target, stoploss, direction):
    rr = calculate_rr(entry, target, stoploss, direction)
    
    if direction == "long":
        reward = target - entry
        risk = entry - stoploss
    elif direction == "short":
        reward = entry - target
        risk = stoploss - entry
    else:
        return 0, 0, 0
    
    return rr, reward, risk
    
rr, reward, risk = analyze_trade(3370, 3394, 3358, "long")
print(f"\nReward: {reward} ticks")
print(f"Risk: {risk} ticks")
print(f"R:R: {rr}")


def check_setup(rr, confluences, rules_followed, trades_today):
    print(f"\n--- Checking Setup ---")
    print(f"R:R: {rr} | Confluences: {confluences}/5 | Rules: {rules_followed} | Trades today: {trades_today}")

    if trades_today >= 2:
        return "🛑 MAX TRADES REACHED - STOP"
    if not rules_followed:
        return "⛔ RULES NOT FOLLOWED - SKIP"
    if rr >= 2 and confluences >= 3:
        return "🌟 A+ SETUP - TAKE THE TRADE!"
    elif rr >= 2 and confluences < 3:
        return "⚠️ Good R:R but low confluence - WAIT"
    elif rr < 2 and confluences >= 3:
        return "⚠️ Good confluence but R:R too low - WAIT"
    else:
        return "⛔ SKIP - Does not meet criteria"

print(check_setup(3.5, 4, True, 0))   
print(check_setup(1.5, 4, True, 0))   
print(check_setup(3.5, 2, True, 0))   
print(check_setup(3.5, 4, True, 2))   
print(check_setup(3.5, 4, False, 0))  


def calculate_stats(trades):
    total_pnl = 0
    wins = 0
    losses = 0

    for trade in trades:
        total_pnl += trade["pnl"]
        if trade["pnl"] > 0:
            wins += 1
        else:
            losses += 1

    total = wins + losses
    win_rate = (wins / total * 100) if total > 0 else 0
    avg_win = sum(t["pnl"] for t in trades if t["pnl"] > 0) / wins if wins > 0 else 0
    avg_loss = sum(t["pnl"] for t in trades if t["pnl"] < 0) / losses if losses > 0 else 0

    return {
        "total": total,
        "wins": wins,
        "losses": losses,
        "win_rate": round(win_rate, 1),
        "total_pnl": total_pnl,
        "avg_win": round(avg_win, 2),
        "avg_loss": round(avg_loss, 2)
    }

# Your real trades!
my_trades = [
    {"pair": "GC1!", "pnl": 615},
    {"pair": "GC1!", "pnl": 800},
    {"pair": "GC1!", "pnl": 550},
    {"pair": "NQM6", "pnl": -220},
    {"pair": "NQM6", "pnl": -260},
    {"pair": "GC1!", "pnl": -100},
    {"pair": "NQM6", "pnl": 1000},
    {"pair": "NQM6", "pnl": 1125},
]

stats = calculate_stats(my_trades)
print(f"\n📊 YOUR TRADING STATS")
print(f"Total Trades : {stats['total']}")
print(f"Wins         : {stats['wins']}")
print(f"Losses       : {stats['losses']}")
print(f"Win Rate     : {stats['win_rate']}%")
print(f"Total P&L    : ${stats['total_pnl']}")
print(f"Avg Win      : ${stats['avg_win']}")
print(f"Avg Loss     : ${stats['avg_loss']}")
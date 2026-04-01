
import os
from datetime import date


print("--- Writing a file ---")

with open("my_first_file.txt", "w") as f:
    f.write("Hello from Python!\n")
    f.write("This is my trading journal.\n")

print("File created!")

# Reading it back
with open("my_first_file.txt", "r") as f:
    content = f.read()
    print(content)

VAULT_PATH = r"C:\Users\User\OneDrive\Documents\Obsidian Vault\Trade Journal"

def create_trade_note(date, pair, direction, entry,
                       target, stoploss, lots, rr,
                       pnl, strategy, setup, timeframe,
                       risk_level, status, notes=""):

    if direction.lower() == "long":
        reward = target - entry
        risk = entry - stoploss
    else:
        reward = entry - target
        risk = stoploss - entry

    rr_calc = round(reward / risk, 2) if risk > 0 else 0


    note_content = f"""---
date: {date}
account: papertrade
pair: {pair}
strategy: {strategy}
lots: {lots}
risk_reward: {rr}
type: {direction}
entry: {entry}
target: {target}
stoploss: {stoploss}
net_pnl: {pnl}
avg_rr: {rr_calc}
risk: {risk_level}
status: {status}
setup: {setup}
timeframe: {timeframe}
tags: [trade, journal]
---

[[Trade Execution Plan]] | [[Auction Market Theory]] | [[Orderflow & Delta]] | [[Risk Management]] | [[Psychology Rules]]

# 📋 Trade: {date} {pair} {direction}

## 📊 Trade Log
| Field | Value |
|-------|-------|
| 📅 Date | {date} |
| 🏦 Account | papertrade |
| 📈 Pair | {pair} |
| 🔄 Type | {direction} |
| 📐 Lots | {lots} |
| ⚖️ Risk/Reward | {rr} |
| 🎯 Entry | {entry} |
| 🏹 Target | {target} |
| 🛑 Stoploss | {stoploss} |
| 📊 Reward | {reward} ticks |
| 💵 Net P&L | ${pnl} |
| 🧠 Strategy | {strategy} |
| ⏱️ Timeframe | {timeframe} |
| 🔍 Setup | {setup} |
| ⚠️ Risk Level | {risk_level} |
| 🏁 Status | {status} |

## 📝 Trade Notes
{notes}

## 🔗 Related
- [[Auction Market Theory]]
- [[Orderflow & Delta]]
- [[Risk Management]]
- [[Psychology Rules]]
"""

    filename = f"{date} {pair} {direction}.md"
    filepath = os.path.join(VAULT_PATH, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(note_content)

    print(f"✅ Created: {filename}")
    return filepath


create_trade_note(
    date="2026-04-01",
    pair="GC1!",
    direction="Short",
    entry=4652.1,
    target=4640.9,
    stoploss=4654.1,
    lots=1,
    rr="1:5",
    pnl=1190,
    strategy="Auction Theory",
    setup="VWAAP SET UP",
    timeframe="1-15M",
    risk_level="LOW-RISK",
    status="Done",
    notes="AGGRESSIVE BUYER > Absorption > SELLER AGGRESSION"
)

trades_to_log = [
    {
        "date": "2026-04-01",
        "pair": "NQM6",
        "direction": "Short",
        "entry": 23554.5,
        "target": 23453.5,
        "stoploss": 23576.25,
        "lots": 1,
        "rr": "1:4",
        "pnl": 1490,
        "strategy": "Auction Theory",
        "setup": "VWAAP SET UP",
        "timeframe": "1-5M",
        "risk_level": "LOW-RISK",
        "status": "Done",
        "notes": "I Feel better and better after using VWAP."
    }
]

print("\n--- Logging multiple trades ---")
for trade in trades_to_log:
    create_trade_note(**trade)

print("\n🎉 All trades logged to Obsidian!")
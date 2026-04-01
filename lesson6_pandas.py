
import pandas as pd


print("--- My Trade Data ---")

data = {
    "date":      ["2026-03-18", "2026-03-18", "2026-03-19", "2026-03-20",
                  "2026-03-24", "2026-03-24", "2026-03-25", "2026-03-26",
                  "2026-03-26", "2026-03-26", "2026-03-26", "2026-03-27",
                  "2026-03-27", "2026-03-27", "2026-03-27", "2026-03-27"],

    "account":   ["Lucid", "Lucid", "Lucid", "Papertrade",
                  "Papertrade", "Lucid", "Lucid", "Papertrade",
                  "Lucid", "Lucid", "Lucid", "Papertrade",
                  "Lucid", "Lucid", "Papertrade", "Papertrade"],

    "pair":      ["GC1!", "GC1!", "GC1!", "GC1!",
                  "GC1!", "NQM6", "NQM6", "NQM6",
                  "NQM6", "NQM6", "NQM6", "GC1!",
                  "GC1!", "GC1!", "NQM6", "NQM6"],

    "type":      ["Long", "Long", "Short", "Short",
                  "Long", "Long", "Long", "Long",
                  "Long", "Short", "Long", "Long",
                  "Long", "Long", "Short", "Short"],

    "pnl":       [615, 800, 550, 1500,
                  1500, 1000, 1000, 1125,
                  -220, -260, -130, 1330,
                  -100, -100, 512, 1000],

    "status":    ["Done", "Done", "Done", "Done",
                  "Done", "Done", "Done", "Done",
                  "SL Hit", "SL Hit", "SL Hit", "Done",
                  "SL Hit", "SL Hit", "Done", "Done"],

    "risk":      ["LOW-RISK", "HALF-RISK", "LOW-RISK", "LOW-RISK",
                  "LOW-RISK", "LOW-RISK", "LOW-RISK", "LOW-RISK",
                  "LOW-RISK", "HALF-RISK", "LOW-RISK", "LOW-RISK",
                  "LOW-RISK", "LOW-RISK", "LOW-RISK", "LOW-RISK"],

    "setup":     ["POC NEGATIVE", "POC POSITIVE", "AGGRESSIVE O", "ORB",
                  "ORB", "D Profile", "80% Rules", "D profile break",
                  "ORB", "Reversal", "Absorption", "P profile",
                  "P profile", "P profile", "VWAP SET UP", "VWAP SET UP"],
}

df = pd.DataFrame(data)

print(df.head())          # first 5 rows
print(f"\nShape: {df.shape}")  # rows, columns

print("\n📊 Basic P&L Stats:")
print(f"Total P&L    : ${df['pnl'].sum()}")
print(f"Average P&L  : ${df['pnl'].mean():.2f}")
print(f"Best Trade   : ${df['pnl'].max()}")
print(f"Worst Trade  : ${df['pnl'].min()}")
print(f"Total Trades : {len(df)}")

wins = len(df[df['pnl'] > 0])
losses = len(df[df['pnl'] < 0])
win_rate = wins / len(df) * 100
print(f"\n✅ Wins      : {wins}")
print(f"❌ Losses    : {losses}")
print(f"📈 Win Rate  : {win_rate:.1f}%")

print("\n🏦 Lucid Account:")
lucid = df[df['account'] == 'Lucid']
print(f"Trades  : {len(lucid)}")
print(f"P&L     : ${lucid['pnl'].sum()}")
print(f"Win Rate: {len(lucid[lucid['pnl'] > 0]) / len(lucid) * 100:.1f}%")

print("\n📝 Papertrade Account:")
paper = df[df['account'] == 'Papertrade']
print(f"Trades  : {len(paper)}")
print(f"P&L     : ${paper['pnl'].sum()}")
print(f"Win Rate: {len(paper[paper['pnl'] > 0]) / len(paper) * 100:.1f}%")

print("\n📊 Performance by Pair:")
pair_stats = df.groupby('pair')['pnl'].agg(['sum', 'mean', 'count'])
pair_stats.columns = ['Total P&L', 'Avg P&L', 'Trades']
print(pair_stats)

print("\n🎯 Performance by Setup:")
setup_stats = df.groupby('setup')['pnl'].agg(['sum', 'count', 'mean'])
setup_stats.columns = ['Total P&L', 'Trades', 'Avg P&L']
setup_stats = setup_stats.sort_values('Total P&L', ascending=False)
print(setup_stats)

gross_profit = df[df['pnl'] > 0]['pnl'].sum()
gross_loss = abs(df[df['pnl'] < 0]['pnl'].sum())
profit_factor = gross_profit / gross_loss
print(f"\n💰 Profit Factor: {profit_factor:.2f}")
print("(Above 1.5 = good strategy, above 2.0 = excellent)")

print("\n🏆 Your Best Setup by Total P&L:")
best = df.groupby('setup')['pnl'].sum().sort_values(ascending=False)
print(best.head(3))

print("\n📅 P&L by Date:")
daily = df.groupby('date')['pnl'].sum().sort_values(ascending=False)
print(daily)
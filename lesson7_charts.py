

import pandas as pd
import matplotlib.pyplot as plt


data = {
    "date":    ["2026-03-18", "2026-03-18", "2026-03-19", "2026-03-20",
                "2026-03-24", "2026-03-24", "2026-03-25", "2026-03-26",
                "2026-03-26", "2026-03-26", "2026-03-26", "2026-03-27",
                "2026-03-27", "2026-03-27", "2026-03-27", "2026-03-27"],
    "account": ["Lucid", "Lucid", "Lucid", "Papertrade",
                "Papertrade", "Lucid", "Lucid", "Papertrade",
                "Lucid", "Lucid", "Lucid", "Papertrade",
                "Lucid", "Lucid", "Papertrade", "Papertrade"],
    "pair":    ["GC1!", "GC1!", "GC1!", "GC1!",
                "GC1!", "NQM6", "NQM6", "NQM6",
                "NQM6", "NQM6", "NQM6", "GC1!",
                "GC1!", "GC1!", "NQM6", "NQM6"],
    "pnl":     [615, 800, 550, 1500,
                1500, 1000, 1000, 1125,
                -220, -260, -130, 1330,
                -100, -100, 512, 1000],
    "setup":   ["POC NEGATIVE", "POC POSITIVE", "AGGRESSIVE O", "ORB",
                "ORB", "D Profile", "80% Rules", "D profile break",
                "ORB", "Reversal", "Absorption", "P profile",
                "P profile", "P profile", "VWAP SET UP", "VWAP SET UP"],
    "status":  ["Done", "Done", "Done", "Done",
                "Done", "Done", "Done", "Done",
                "SL Hit", "SL Hit", "SL Hit", "Done",
                "SL Hit", "SL Hit", "Done", "Done"],
}

df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date').reset_index(drop=True)


df['cumulative_pnl'] = df['pnl'].cumsum()

plt.figure(figsize=(12, 5))
plt.plot(range(len(df)), df['cumulative_pnl'],
         color='#00ff88', linewidth=2.5, marker='o', markersize=5)
plt.fill_between(range(len(df)), df['cumulative_pnl'],
                 alpha=0.15, color='#00ff88')
plt.axhline(y=0, color='white', linestyle='--', alpha=0.3)
plt.title('📈 Cumulative P&L Curve', color='white', fontsize=14, pad=15)
plt.xlabel('Trade Number', color='white')
plt.ylabel('Cumulative P&L ($)', color='white')
plt.tick_params(colors='white')
plt.gca().set_facecolor('#1a1a2e')
plt.gcf().set_facecolor('#0f0f23')
plt.gca().spines['bottom'].set_color('#444')
plt.gca().spines['left'].set_color('#444')
plt.gca().spines['top'].set_color('#444')
plt.gca().spines['right'].set_color('#444')
plt.tight_layout()
plt.savefig('chart1_pnl_curve.png', dpi=150, bbox_inches='tight')
plt.show()


colors = ['#00ff88' if p > 0 else '#ff4444' for p in df['pnl']]

plt.figure(figsize=(14, 5))
bars = plt.bar(range(len(df)), df['pnl'], color=colors, width=0.7)
plt.axhline(y=0, color='white', linestyle='-', alpha=0.3)
plt.title('📊 Individual Trade P&L', color='white', fontsize=14, pad=15)
plt.xlabel('Trade Number', color='white')
plt.ylabel('P&L ($)', color='white')
plt.tick_params(colors='white')
plt.gca().set_facecolor('#1a1a2e')
plt.gcf().set_facecolor('#0f0f23')
for spine in plt.gca().spines.values():
    spine.set_color('#444')
plt.tight_layout()
plt.savefig('chart2_individual_trades.png', dpi=150, bbox_inches='tight')
plt.show()


setup_pnl = df.groupby('setup')['pnl'].sum().sort_values(ascending=True)
colors_setup = ['#ff4444' if v < 0 else '#00ff88' for v in setup_pnl.values]

plt.figure(figsize=(12, 6))
bars = plt.barh(setup_pnl.index, setup_pnl.values, color=colors_setup)
plt.axvline(x=0, color='white', linestyle='--', alpha=0.3)
plt.title('🎯 P&L by Setup', color='white', fontsize=14, pad=15)
plt.xlabel('Total P&L ($)', color='white')
plt.tick_params(colors='white')
plt.gca().set_facecolor('#1a1a2e')
plt.gcf().set_facecolor('#0f0f23')
for spine in plt.gca().spines.values():
    spine.set_color('#444')
plt.tight_layout()
plt.savefig('chart3_setup_performance.png', dpi=150, bbox_inches='tight')
plt.show()


accounts = ['Lucid', 'Papertrade']
pnls = [df[df['account']=='Lucid']['pnl'].sum(),
        df[df['account']=='Papertrade']['pnl'].sum()]
win_rates = [
    len(df[(df['account']=='Lucid') & (df['pnl']>0)]) /
    len(df[df['account']=='Lucid']) * 100,
    len(df[(df['account']=='Papertrade') & (df['pnl']>0)]) /
    len(df[df['account']=='Papertrade']) * 100
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
fig.patch.set_facecolor('#0f0f23')

ax1.bar(accounts, pnls, color=['#4488ff', '#00ff88'], width=0.5)
ax1.set_title('Total P&L by Account', color='white', fontsize=12)
ax1.set_ylabel('P&L ($)', color='white')
ax1.tick_params(colors='white')
ax1.set_facecolor('#1a1a2e')
for spine in ax1.spines.values():
    spine.set_color('#444')

ax2.bar(accounts, win_rates, color=['#4488ff', '#00ff88'], width=0.5)
ax2.set_title('Win Rate by Account', color='white', fontsize=12)
ax2.set_ylabel('Win Rate (%)', color='white')
ax2.set_ylim(0, 110)
ax2.tick_params(colors='white')
ax2.set_facecolor('#1a1a2e')
for spine in ax2.spines.values():
    spine.set_color('#444')

plt.suptitle('🏦 Lucid vs Papertrade', color='white', fontsize=14, y=1.02)
plt.tight_layout()
plt.savefig('chart4_account_comparison.png', dpi=150, bbox_inches='tight')
plt.show()

print("✅ All 4 charts saved!")
print("📁 Check your Trading_Python folder for the PNG files")
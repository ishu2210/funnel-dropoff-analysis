import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('funnel_events_sample.csv')

step_order = ['visited_site', 'signup_started', 'details_filled', 'email_verified', 'purchase_completed']

df = df.drop_duplicates(subset=['user_id', 'step'])

stage_counts = df.groupby('step')['user_id'].nunique().reindex(step_order)

funnel = pd.DataFrame({'step': step_order, 'users': stage_counts.values})
funnel['conversion_from_prev_%'] = (funnel['users'] / funnel['users'].shift(1) * 100).round(1)
funnel.loc[0, 'conversion_from_prev_%'] = 100.0
funnel['drop_off_%'] = (100 - funnel['conversion_from_prev_%']).round(1)

print(funnel)

biggest_drop_idx = funnel['drop_off_%'][1:].idxmax()
print(f"\nBiggest drop-off: {funnel.loc[biggest_drop_idx-1,'step']} -> {funnel.loc[biggest_drop_idx,'step']} ({funnel.loc[biggest_drop_idx,'drop_off_%']}% drop)")

plt.figure(figsize=(8,5))
plt.bar(funnel['step'], funnel['users'], color=['#2C5FDB' if i != biggest_drop_idx else '#E15B5B' for i in range(len(funnel))])
plt.title('User Funnel - Drop-off Analysis')
plt.ylabel('Unique Users')
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig('funnel_chart.png')
print("\nChart saved as funnel_chart.png")
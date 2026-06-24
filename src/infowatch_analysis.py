import matplotlib.pyplot as plt
import numpy as np

# Настройка стиля
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['font.size'] = 10

# ========== ГРАФИК А: Динамика утечек ==========
years = [2023, 2024, 2025]
leaks_count = [12419, 9095, 5985]
leaks_records = [48977, 28105, 24459]

fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Количество утечек
ax1.bar(years, leaks_count, color=['#e74c3c', '#f39c12', '#2ecc71'], alpha=0.7)
ax1.plot(years, leaks_count, 'o-', color='#2c3e50', linewidth=2, markersize=8)
ax1.set_title('Количество утечек данных в мире', fontsize=12, fontweight='bold')
ax1.set_xlabel('Год')
ax1.set_ylabel('Количество утечек')
ax1.grid(True, alpha=0.3, axis='y')

for i, (x, y) in enumerate(zip(years, leaks_count)):
    ax1.text(x, y + 200, f'{y:,}', ha='center', fontsize=9)

# Утекшие записи
ax2.bar(years, leaks_records, color=['#e74c3c', '#f39c12', '#2ecc71'], alpha=0.7)
ax2.plot(years, leaks_records, 'o-', color='#2c3e50', linewidth=2, markersize=8)
ax2.set_title('Утекшие записи ПДн в мире (млн)', fontsize=12, fontweight='bold')
ax2.set_xlabel('Год')
ax2.set_ylabel('Количество записей (млн)')
ax2.grid(True, alpha=0.3, axis='y')

for i, (x, y) in enumerate(zip(years, leaks_records)):
    ax2.text(x, y + 1000, f'{y:,}', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig('graphs/infowatch_dynamics.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График А сохранён")

# ========== ГРАФИК Б: Доля России ==========
years_russia = [2023, 2024, 2025]
russia_share = [7, 9, 12]

fig2, ax = plt.subplots(figsize=(8, 6))
bars = ax.bar(years_russia, russia_share, color=['#3498db', '#3498db', '#e74c3c'], alpha=0.7)
ax.set_title('Доля России в мировых утечках данных', fontsize=12, fontweight='bold')
ax.set_xlabel('Год')
ax.set_ylabel('Доля, %')
ax.set_ylim(0, 15)
ax.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars, russia_share):
    ax.text(bar.get_x() + bar.get_width()/2., val + 0.5, f'{val}%', ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('graphs/infowatch_russia_share.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График Б сохранён")

# ========== ГРАФИК В: Типы инцидентов (круговая диаграмма) ==========
incident_types = ['Кибератаки', 'Случайные действия\nсотрудников', 'Умышленные действия\nсотрудников', 'Прочие']
incident_shares = [93.7, 1.9, 1.8, 2.6]
colors_inc = ['#e74c3c', '#f39c12', '#3498db', '#95a5a6']

fig3, ax = plt.subplots(figsize=(8, 8))
wedges, texts, autotexts = ax.pie(
    incident_shares,
    labels=incident_types,
    autopct='%1.1f%%',
    colors=colors_inc,
    startangle=90,
    textprops={'fontsize': 10}
)
ax.set_title('Типы инцидентов, приведших к утечкам данных (2025 г.)', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('graphs/infowatch_incident_types.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График В сохранён")

# ========== ГРАФИК Г: Типы утекших данных ==========
data_types = ['Персональные\nданные', 'Коммерческая\nтайна', 'Платежная\nинформация', 'Не определено']
data_shares = [74, 32, 4, 20]
colors_data = ['#2ecc71', '#e74c3c', '#3498db', '#95a5a6']

fig4, ax = plt.subplots(figsize=(8, 6))
bars = ax.bar(data_types, data_shares, color=colors_data, alpha=0.8)
ax.set_title('Типы утекших данных (2025 г.)', fontsize=12, fontweight='bold')
ax.set_ylabel('Доля в утечках, %')
ax.set_ylim(0, 80)
ax.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars, data_shares):
    ax.text(bar.get_x() + bar.get_width()/2., val + 1, f'{val}%', ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('graphs/infowatch_data_types.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График Г сохранён")

print("\n✅ Все графики сохранены в папку 'graphs/'")
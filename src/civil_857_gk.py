import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Создаем папку для результатов
os.makedirs('civil_analysis', exist_ok=True)

print("="*60)
print("АНАЛИЗ ГРАЖДАНСКИХ ДЕЛ ПО СТ. 857 ГК РФ")
print("="*60)

# ========== 1. ЗАГРУЗКА ДАННЫХ ==========
df_civil = pd.read_excel("civil_857_gk.xlsx")
print(f"✅ Загружено {len(df_civil)} лет данных")
print(f"Период: {df_civil['year'].min()} - {df_civil['year'].max()} гг.")

# Рассчитываем дополнительные показатели
df_civil['satisfied_pct'] = (df_civil['satisfied'] / df_civil['total_cases'] * 100).round(1)
df_civil['rejected_pct'] = (df_civil['rejected'] / df_civil['total_cases'] * 100).round(1)
df_civil['court_orders_pct'] = (df_civil['court_orders'] / df_civil['total_cases'] * 100).round(1)

print("\n📊 Данные:")
print(df_civil[['year', 'total_cases', 'satisfied_pct', 'court_orders_pct']])

# ========== 2. ГРАФИК 1: Динамика количества дел ==========
fig1, ax1 = plt.subplots(figsize=(14, 8))

years = df_civil['year'].astype(str)

ax1.plot(years, df_civil['total_cases'], 'o-', linewidth=2.5, markersize=8, 
         color='#3498db', label='Всего дел')
ax1.plot(years, df_civil['satisfied'], 's-', linewidth=2, markersize=6, 
         color='#2ecc71', label='Удовлетворено')
ax1.plot(years, df_civil['rejected'], '^-', linewidth=2, markersize=6, 
         color='#e74c3c', label='Отказано')

ax1.set_title('Динамика дел о защите прав потребителей\nфинансово-кредитными учреждениями (ст. 857 ГК РФ)', 
              fontsize=14, fontweight='bold')
ax1.set_xlabel('Год', fontsize=12)
ax1.set_ylabel('Количество дел', fontsize=12)
ax1.legend(loc='upper right')
ax1.grid(True, alpha=0.3)

# Добавляем значения на точки
for i, (x, y) in enumerate(zip(years, df_civil['total_cases'])):
    ax1.text(i, y + 5000, f'{y:,}', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig('civil_analysis/1_cases_dynamics.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 1: Динамика количества дел")

# ========== 3. ГРАФИК 2: Доля удовлетворенных и судебных приказов ==========
fig2, (ax2, ax3) = plt.subplots(1, 2, figsize=(14, 6))

# График доли удовлетворенных
ax2.plot(years, df_civil['satisfied_pct'], 'o-', linewidth=2.5, markersize=8, 
         color='#2ecc71', label='Удовлетворено')
ax2.set_title('Доля удовлетворенных исков по ст. 857 ГК РФ', fontsize=12, fontweight='bold')
ax2.set_xlabel('Год', fontsize=10)
ax2.set_ylabel('Процент', fontsize=10)
ax2.grid(True, alpha=0.3)
ax2.set_ylim(0, 100)
ax2.axhline(y=80, color='gray', linestyle='--', alpha=0.5, label='Порог 80%')
ax2.legend()

for i, (x, y) in enumerate(zip(years, df_civil['satisfied_pct'])):
    ax2.text(i, y + 2, f'{y}%', ha='center', fontsize=9)

# График доли судебных приказов
ax3.plot(years, df_civil['court_orders_pct'], 's-', linewidth=2.5, markersize=8, 
         color='#f39c12', label='Судебные приказы')
ax3.set_title('Доля судебных приказов в делах по ст. 857 ГК РФ', fontsize=12, fontweight='bold')
ax3.set_xlabel('Год', fontsize=10)
ax3.set_ylabel('Процент', fontsize=10)
ax3.grid(True, alpha=0.3)
ax3.set_ylim(0, 100)
ax3.legend()

for i, (x, y) in enumerate(zip(years, df_civil['court_orders_pct'])):
    ax3.text(i, y + 2, f'{y}%', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig('civil_analysis/2_percentages.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 2: Доли удовлетворенных и судебных приказов")

# ========== 4. ГРАФИК 3: Сравнение 2016 vs 2024 ==========
fig3, ax4 = plt.subplots(figsize=(10, 8))

years_compare = [2016, 2024]
metrics = {
    'Всего дел': [df_civil[df_civil['year']==2016]['total_cases'].values[0] / 1000,
                  df_civil[df_civil['year']==2024]['total_cases'].values[0] / 1000],
    'Удовлетворено': [df_civil[df_civil['year']==2016]['satisfied'].values[0] / 1000,
                      df_civil[df_civil['year']==2024]['satisfied'].values[0] / 1000],
    'Судебные приказы': [df_civil[df_civil['year']==2016]['court_orders'].values[0] / 1000,
                         df_civil[df_civil['year']==2024]['court_orders'].values[0] / 1000]
}

x = np.arange(len(metrics))
width = 0.35

bars1 = ax4.bar(x - width/2, [m[0] for m in metrics.values()], width, 
                label='2016 год', color='#3498db')
bars2 = ax4.bar(x + width/2, [m[1] for m in metrics.values()], width, 
                label='2024 год', color='#e74c3c')

ax4.set_title('Сравнение показателей: 2016 vs 2024\n(тыс. дел)', fontsize=14, fontweight='bold')
ax4.set_xticks(x)
ax4.set_xticklabels(metrics.keys())
ax4.set_ylabel('Количество дел (тыс.)', fontsize=12)
ax4.legend()

# Добавляем проценты изменения
for i, key in enumerate(metrics.keys()):
    change = ((metrics[key][1] - metrics[key][0]) / metrics[key][0] * 100)
    color = '#2ecc71' if change < 0 else '#e74c3c'
    ax4.text(i, max(metrics[key]) + 5, f'{change:+.0f}%', ha='center', 
             fontsize=10, fontweight='bold', color=color)

plt.tight_layout()
plt.savefig('civil_analysis/3_comparison_2016_2024.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 3: Сравнение 2016 vs 2024")

# ========== 5. СОХРАНЕНИЕ РЕЗУЛЬТАТОВ ==========
print("\n💾 Сохранение результатов...")

df_civil.to_excel('civil_analysis/civil_data.xlsx', index=False)

with open('civil_analysis/analysis_report.txt', 'w', encoding='utf-8') as f:
    f.write("АНАЛИЗ ГРАЖДАНСКИХ ДЕЛ ПО СТ. 857 ГК РФ\n")
    f.write("="*60 + "\n\n")
    
    f.write(f"Период анализа: {df_civil['year'].min()} - {df_civil['year'].max()} гг.\n")
    f.write(f"Всего дел за период: {df_civil['total_cases'].sum():,}\n\n")
    
    f.write("КЛЮЧЕВЫЕ ВЫВОДЫ:\n")
    f.write(f"1. Снижение количества дел: {df_civil['total_cases'].iloc[-1]:,} (2024) vs {df_civil['total_cases'].iloc[0]:,} (2016)\n")
    f.write(f"   - Снижение: {(1 - df_civil['total_cases'].iloc[-1]/df_civil['total_cases'].iloc[0])*100:.1f}%\n\n")
    
    f.write(f"2. Рост удовлетворяемости исков:\n")
    f.write(f"   - 2016 год: {df_civil['satisfied_pct'].iloc[0]}%\n")
    f.write(f"   - 2024 год: {df_civil['satisfied_pct'].iloc[-1]}%\n")
    f.write(f"   - Рост: +{df_civil['satisfied_pct'].iloc[-1] - df_civil['satisfied_pct'].iloc[0]:.1f}%\n\n")
    
    f.write(f"3. Рост доли судебных приказов:\n")
    f.write(f"   - 2016 год: {df_civil['court_orders_pct'].iloc[0]}%\n")
    f.write(f"   - 2024 год: {df_civil['court_orders_pct'].iloc[-1]}%\n")
    f.write(f"   - Рост: +{df_civil['court_orders_pct'].iloc[-1] - df_civil['court_orders_pct'].iloc[0]:.1f}%\n")

print("\n✅ Результаты сохранены в папке 'civil_analysis/'")
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Создаем папку для результатов
os.makedirs('criminal_analysis', exist_ok=True)

print("="*60)
print("АНАЛИЗ УГОЛОВНЫХ ДЕЛ ПО СТ. 183 УК РФ")
print("="*60)

# ========== 1. ЗАГРУЗКА ДАННЫХ ==========
df_criminal = pd.read_excel("criminal_183_uk.xlsx")
print(f"✅ Загружено {len(df_criminal)} лет данных")
print(f"Период: {df_criminal['year'].min()} - {df_criminal['year'].max()} гг.")

print("\n📊 Данные:")
print(df_criminal)

# ========== 2. ГРАФИК 1: Динамика осужденных ==========
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

years = df_criminal['year'].astype(str)

# График динамики осужденных
ax1.plot(years, df_criminal['total_convicted'], 'o-', linewidth=2.5, markersize=8, 
         color='#e74c3c', label='Осуждено всего')
ax1.plot(years, df_criminal['fines'], 's-', linewidth=2, markersize=6, 
         color='#2ecc71', label='Штраф')
ax1.plot(years, df_criminal['imprisonment'], '^-', linewidth=2, markersize=6, 
         color='#3498db', label='Лишение свободы')
ax1.plot(years, df_criminal['suspended'], 'd-', linewidth=2, markersize=6, 
         color='#f39c12', label='Условное')

ax1.set_title('Динамика осужденных по ст. 183 УК РФ', fontsize=12, fontweight='bold')
ax1.set_xlabel('Год', fontsize=10)
ax1.set_ylabel('Количество лиц', fontsize=10)
ax1.legend()
ax1.grid(True, alpha=0.3)

# Добавляем значения на точки
for i, (x, y) in enumerate(zip(years, df_criminal['total_convicted'])):
    ax1.text(i, y + 1, f'{y}', ha='center', fontsize=9)

# Круговая диаграмма за 2024 год
last_year = df_criminal.iloc[-1]
labels = ['Штраф', 'Лишение свободы', 'Условное']
sizes = [last_year['fines'], last_year['imprisonment'], last_year['suspended']]
colors = ['#2ecc71', '#e74c3c', '#f39c12']

wedges, texts, autotexts = ax2.pie(sizes, labels=labels, colors=colors, 
                                   autopct='%1.1f%%', startangle=90)
ax2.set_title(f'Структура наказаний по ст. 183 УК РФ\n{last_year["year"]} год (всего осуждено: {last_year["total_convicted"]})', 
              fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('criminal_analysis/1_convicted_dynamics.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 1: Динамика осужденных")

# ========== 3. ГРАФИК 2: Сравнение по частям статьи ==========
# Данные по частям статьи за последний год
parts_data = {
    'Ч. 1': {'convicted': 4, 'fines': 2, 'imprisonment': 0},
    'Ч. 2': {'convicted': 17, 'fines': 7, 'imprisonment': 0},
    'Ч. 3': {'convicted': 28, 'fines': 13, 'imprisonment': 7},
    'Ч. 4': {'convicted': 1, 'fines': 1, 'imprisonment': 0}
}

fig2, ax3 = plt.subplots(figsize=(10, 6))

x = np.arange(len(parts_data))
width = 0.25

bars1 = ax3.bar(x - width, [p['convicted'] for p in parts_data.values()], width, 
                label='Всего осуждено', color='#3498db')
bars2 = ax3.bar(x, [p['fines'] for p in parts_data.values()], width, 
                label='Штраф', color='#2ecc71')
bars3 = ax3.bar(x + width, [p['imprisonment'] for p in parts_data.values()], width, 
                label='Лишение свободы', color='#e74c3c')

ax3.set_title('Осужденные по частям ст. 183 УК РФ (2024 год)', fontsize=12, fontweight='bold')
ax3.set_xlabel('Часть статьи', fontsize=10)
ax3.set_ylabel('Количество лиц', fontsize=10)
ax3.set_xticks(x)
ax3.set_xticklabels(parts_data.keys())
ax3.legend()
ax3.grid(True, alpha=0.3, axis='y')

# Добавляем значения
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax3.text(bar.get_x() + bar.get_width()/2., height + 0.3, 
                    f'{int(height)}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig('criminal_analysis/2_parts_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 2: Сравнение по частям статьи")

# ========== 4. ГРАФИК 3: Динамика мер наказания ==========
fig3, ax4 = plt.subplots(figsize=(12, 6))

# Стековая диаграмма
ax4.stackplot(years, 
              df_criminal['fines'], 
              df_criminal['suspended'], 
              df_criminal['imprisonment'],
              labels=['Штраф', 'Условное', 'Лишение свободы'],
              colors=['#2ecc71', '#f39c12', '#e74c3c'],
              alpha=0.8)

ax4.set_title('Динамика мер наказания по ст. 183 УК РФ', fontsize=12, fontweight='bold')
ax4.set_xlabel('Год', fontsize=10)
ax4.set_ylabel('Количество лиц', fontsize=10)
ax4.legend(loc='upper left')
ax4.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('criminal_analysis/3_punishment_dynamics.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 3: Динамика мер наказания")

# ========== 5. ГРАФИК 4: Сравнение 2016 vs 2024 ==========
fig4, ax5 = plt.subplots(figsize=(10, 8))

years_compare = [2016, 2024]
data_2016 = df_criminal[df_criminal['year']==2016].iloc[0]
data_2024 = df_criminal[df_criminal['year']==2024].iloc[0]

metrics = {
    'Всего осуждено': [data_2016['total_convicted'], data_2024['total_convicted']],
    'Штраф': [data_2016['fines'], data_2024['fines']],
    'Условное': [data_2016['suspended'], data_2024['suspended']],
    'Лишение свободы': [data_2016['imprisonment'], data_2024['imprisonment']]
}

x = np.arange(len(metrics))
width = 0.35

bars1 = ax5.bar(x - width/2, [m[0] for m in metrics.values()], width, 
                label='2016 год', color='#3498db')
bars2 = ax5.bar(x + width/2, [m[1] for m in metrics.values()], width, 
                label='2024 год', color='#e74c3c')

ax5.set_title('Сравнение показателей по ст. 183 УК РФ: 2016 vs 2024', 
              fontsize=12, fontweight='bold')
ax5.set_xticks(x)
ax5.set_xticklabels(metrics.keys())
ax5.set_ylabel('Количество лиц', fontsize=10)
ax5.legend()

# Добавляем проценты изменения
for i, key in enumerate(metrics.keys()):
    change = ((metrics[key][1] - metrics[key][0]) / metrics[key][0] * 100) if metrics[key][0] > 0 else 0
    color = '#2ecc71' if change < 0 else '#e74c3c' if change > 0 else 'gray'
    ax5.text(i, max(metrics[key]) + 1, f'{change:+.0f}%', ha='center', 
             fontsize=9, color=color)

plt.tight_layout()
plt.savefig('criminal_analysis/4_comparison_2016_2024.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 4: Сравнение 2016 vs 2024")

# ========== 6. СОХРАНЕНИЕ РЕЗУЛЬТАТОВ ==========
print("\n💾 Сохранение результатов...")

df_criminal.to_excel('criminal_analysis/criminal_data.xlsx', index=False)

with open('criminal_analysis/analysis_report.txt', 'w', encoding='utf-8') as f:
    f.write("АНАЛИЗ УГОЛОВНЫХ ДЕЛ ПО СТ. 183 УК РФ\n")
    f.write("="*60 + "\n\n")
    
    f.write(f"Период анализа: {df_criminal['year'].min()} - {df_criminal['year'].max()} гг.\n")
    f.write(f"Всего осужденных за период: {df_criminal['total_convicted'].sum()}\n\n")
    
    f.write("КЛЮЧЕВЫЕ ВЫВОДЫ:\n")
    f.write(f"1. Динамика осужденных:\n")
    f.write(f"   - 2016 год: {df_criminal[df_criminal['year']==2016]['total_convicted'].values[0]} чел.\n")
    f.write(f"   - 2024 год: {df_criminal[df_criminal['year']==2024]['total_convicted'].values[0]} чел.\n")
    f.write(f"   - Изменение: {(df_criminal[df_criminal['year']==2024]['total_convicted'].values[0] - df_criminal[df_criminal['year']==2016]['total_convicted'].values[0]):+d} чел.\n\n")
    
    f.write(f"2. Меры наказания (2024 год):\n")
    last = df_criminal.iloc[-1]
    f.write(f"   - Штраф: {last['fines']} чел. ({last['fines']/last['total_convicted']*100:.1f}%)\n")
    f.write(f"   - Условное: {last['suspended']} чел. ({last['suspended']/last['total_convicted']*100:.1f}%)\n")
    f.write(f"   - Лишение свободы: {last['imprisonment']} чел. ({last['imprisonment']/last['total_convicted']*100:.1f}%)\n\n")
    
    f.write("3. Тенденции:\n")
    f.write("   - Преобладание штрафов как основного вида наказания\n")
    f.write("   - Рост числа осужденных по ч. 3 ст. 183 УК РФ (наиболее тяжкой)\n")
    f.write("   - Крайне низкое количество оправдательных приговоров\n")

print("\n✅ Результаты сохранены в папке 'criminal_analysis/'")
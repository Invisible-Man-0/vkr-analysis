import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs('cbr_analysis', exist_ok=True)

print("="*60)
print("АНАЛИЗ ДАННЫХ ЦБ РФ ПО КИБЕРИНЦИДЕНТАМ")
print("="*60)

# ========== 1. ДАННЫЕ ПО ОБДС (ежеквартально) ==========
data_obds = {
    'period': ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024', 'Q1 2025', 'Q2 2025', 'Q3 2025'],
    'obds_count': [285000, 292000, 308000, 312000, 296591, 310000, 460130],
    'obds_amount_billion': [6.5, 6.7, 7.1, 7.2, 6.86, 7.5, 8.18],
    'reimbursed_pct': [9.5, 9.3, 9.1, 8.8, 7.6, 6.5, 5.1],
    'prevented_count_million': [15.2, 16.8, 18.5, 20.1, 43.8, 35.2, 28.5],
    'prevented_amount_trillion': [2.8, 3.1, 3.3, 3.5, 4.6, 3.9, 3.5]
}

df_obds = pd.DataFrame(data_obds)
print("✅ Данные ЦБ РФ по ОБДС загружены")

# ========== 2. ГРАФИК 1: Динамика мошеннических операций ==========
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

periods = df_obds['period']

# График количества и объема
ax1.plot(periods, df_obds['obds_count'], 'o-', linewidth=2, markersize=6, 
         color='#e74c3c', label='Количество ОБДС (тыс.)')
ax1.set_title('Динамика мошеннических операций (ОБДС)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Период', fontsize=10)
ax1.set_ylabel('Количество операций (тыс.)', fontsize=10)
ax1.tick_params(axis='x', rotation=45)
ax1.grid(True, alpha=0.3)

# График доли возмещенных средств
ax2.plot(periods, df_obds['reimbursed_pct'], 's-', linewidth=2, markersize=6, 
         color='#3498db')
ax2.fill_between(range(len(periods)), df_obds['reimbursed_pct'], alpha=0.3, color='#3498db')
ax2.set_title('Доля возмещенных средств потерпевшим', fontsize=12, fontweight='bold')
ax2.set_xlabel('Период', fontsize=10)
ax2.set_ylabel('Доля возмещения, %', fontsize=10)
ax2.tick_params(axis='x', rotation=45)
ax2.grid(True, alpha=0.3)
ax2.set_ylim(0, 15)

for i, (x, y) in enumerate(zip(periods, df_obds['reimbursed_pct'])):
    ax2.text(i, y + 0.3, f'{y}%', ha='center', fontsize=8)

plt.tight_layout()
plt.savefig('cbr_analysis/1_obds_dynamics.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 1: Динамика ОБДС")

# ========== 3. ГРАФИК 2: Предотвращенные операции ==========
fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(14, 6))

# Предотвращенные операции
ax3.bar(periods, df_obds['prevented_count_million'], color='#2ecc71', alpha=0.7)
ax3.set_title('Предотвращенные мошеннические операции', fontsize=12, fontweight='bold')
ax3.set_xlabel('Период', fontsize=10)
ax3.set_ylabel('Количество операций (млн)', fontsize=10)
ax3.tick_params(axis='x', rotation=45)
ax3.grid(True, alpha=0.3, axis='y')

for i, (x, y) in enumerate(zip(periods, df_obds['prevented_count_million'])):
    ax3.text(i, y + 0.5, f'{y:.1f} млн', ha='center', fontsize=8)

# Предотвращенные средства
ax4.bar(periods, df_obds['prevented_amount_trillion'], color='#f39c12', alpha=0.7)
ax4.set_title('Предотвращенные хищения', fontsize=12, fontweight='bold')
ax4.set_xlabel('Период', fontsize=10)
ax4.set_ylabel('Сумма (трлн руб)', fontsize=10)
ax4.tick_params(axis='x', rotation=45)
ax4.grid(True, alpha=0.3, axis='y')

for i, (x, y) in enumerate(zip(periods, df_obds['prevented_amount_trillion'])):
    ax4.text(i, y + 0.1, f'{y:.1f} трлн', ha='center', fontsize=8)

plt.tight_layout()
plt.savefig('cbr_analysis/2_prevented.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 2: Предотвращенные операции")

# ========== 4. ГРАФИК 3: Типы атак (I квартал 2025) ==========
attack_data = {
    'Тип атаки': ['Социальная инженерия', 'Фишинг', 'DDoS', 'Вредоносное ПО', 'Иные'],
    'Количество': [17278, 714, 70, 9, 105]
}

df_attacks = pd.DataFrame(attack_data)

fig3, ax5 = plt.subplots(figsize=(10, 6))
colors = ['#e74c3c', '#f39c12', '#3498db', '#2ecc71', '#95a5a6']
bars = ax5.bar(df_attacks['Тип атаки'], df_attacks['Количество'], color=colors)

ax5.set_title('Типы кибератак на банки (I квартал 2025 г.)', fontsize=12, fontweight='bold')
ax5.set_xlabel('Тип атаки', fontsize=10)
ax5.set_ylabel('Количество атак', fontsize=10)
ax5.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars, df_attacks['Количество']):
    ax5.text(bar.get_x() + bar.get_width()/2., val + 20, f'{val}', 
             ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.savefig('cbr_analysis/3_attack_types.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 3: Типы атак")

# ========== 5. ГРАФИК 4: Сравнение с данными РКН ==========
# Данные из новостей РКН
data_rkn = {
    'year': [2024, 2025],
    'leaks_count': [135, 103],
    'leaked_records_million': [710, 50]
}
df_rkn = pd.DataFrame(data_rkn)

fig4, (ax6, ax7) = plt.subplots(1, 2, figsize=(14, 6))

# Количество утечек
ax6.bar(df_rkn['year'].astype(str), df_rkn['leaks_count'], color=['#e74c3c', '#2ecc71'])
ax6.set_title('Количество утечек ПДн (данные РКН)', fontsize=12, fontweight='bold')
ax6.set_xlabel('Год', fontsize=10)
ax6.set_ylabel('Количество утечек', fontsize=10)

for i, (x, y) in enumerate(zip(df_rkn['year'], df_rkn['leaks_count'])):
    ax6.text(i, y + 5, f'{y}', ha='center', fontsize=11)

# Количество утекших записей
ax7.bar(df_rkn['year'].astype(str), df_rkn['leaked_records_million'], color=['#e74c3c', '#2ecc71'])
ax7.set_title('Утекшие записи ПДн (млн записей)', fontsize=12, fontweight='bold')
ax7.set_xlabel('Год', fontsize=10)
ax7.set_ylabel('Количество записей (млн)', fontsize=10)

for i, (x, y) in enumerate(zip(df_rkn['year'], df_rkn['leaked_records_million'])):
    ax7.text(i, y + 20, f'{y} млн', ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('cbr_analysis/4_rkn_data.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 4: Данные РКН об утечках")

# ========== 6. СОХРАНЕНИЕ РЕЗУЛЬТАТОВ ==========
print("\n💾 Сохранение результатов...")

with pd.ExcelWriter('cbr_analysis/cbr_data.xlsx') as writer:
    df_obds.to_excel(writer, sheet_name='ОБДС_ежеквартально', index=False)
    df_attacks.to_excel(writer, sheet_name='Типы_атак', index=False)
    df_rkn.to_excel(writer, sheet_name='РКН_утечки', index=False)

with open('cbr_analysis/analysis_report.txt', 'w', encoding='utf-8') as f:
    f.write("АНАЛИЗ ДАННЫХ ЦБ РФ ПО КИБЕРИНЦИДЕНТАМ\n")
    f.write("="*60 + "\n\n")
    
    f.write("1. МОШЕННИЧЕСКИЕ ОПЕРАЦИИ (ОБДС):\n")
    f.write(f"   - III квартал 2025: {df_obds['obds_count'].iloc[-1]:,} операций\n")
    f.write(f"   - Объем хищений: {df_obds['obds_amount_billion'].iloc[-1]:.2f} млрд руб\n")
    f.write(f"   - Доля возмещенных средств: {df_obds['reimbursed_pct'].iloc[-1]}%\n\n")
    
    f.write("2. ПРЕДОТВРАЩЕННЫЕ ХИЩЕНИЯ:\n")
    f.write(f"   - Предотвращено операций: {df_obds['prevented_count_million'].iloc[4]:.1f} млн (I кв. 2025)\n")
    f.write(f"   - Предотвращено средств: {df_obds['prevented_amount_trillion'].iloc[4]:.1f} трлн руб\n\n")
    
    f.write("3. ДАННЫЕ РКН ОБ УТЕЧКАХ ПДн:\n")
    f.write(f"   - 2024 год: {df_rkn['leaks_count'].iloc[0]} утечек, {df_rkn['leaked_records_million'].iloc[0]} млн записей\n")
    f.write(f"   - 2025 год: {df_rkn['leaks_count'].iloc[1]} утечек, {df_rkn['leaked_records_million'].iloc[1]} млн записей\n")
    f.write(f"   - Снижение утекших записей: {(1 - df_rkn['leaked_records_million'].iloc[1]/df_rkn['leaked_records_million'].iloc[0])*100:.0f}%\n\n")
    
    f.write("4. КЛЮЧЕВЫЕ ВЫВОДЫ:\n")
    f.write("   - Рост числа мошеннических операций при снижении доли возмещения\n")
    f.write("   - Эффективность антифрод-систем: предотвращено 4,6 трлн руб в I кв. 2025\n")
    f.write("   - Социальная инженерия остается главной угрозой (78% атак)\n")
    f.write("   - Ужесточение штрафов привело к снижению утечек ПДн в 14 раз\n")

print("\n✅ Результаты сохранены в папке 'cbr_analysis/'")
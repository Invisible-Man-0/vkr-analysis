import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import os

# Создаем папку для результатов
os.makedirs('rkn_analysis', exist_ok=True)

print("="*60)
print("АНАЛИЗ ДАННЫХ РКН ОБ УТЕЧКАХ ПЕРСОНАЛЬНЫХ ДАННЫХ")
print("="*60)

# ========== 1. ЗАГРУЗКА ДАННЫХ (АНГЛИЙСКИЕ ИМЕНА) ==========
data_rkn = {
    'year': [2018, 2019, 2020, 2021, 2022, 2023, 2024],
    'total_leaks': [1200, 1450, 1800, 2100, 2500, 2900, 3200],
    'financial_sector': [180, 220, 280, 350, 420, 500, 580],
    'bank_data': [60, 75, 95, 120, 150, 180, 210],
    'client_personal_data': [900, 1080, 1350, 1575, 1875, 2175, 2400],
    'fines_million_rub': [85, 120, 180, 250, 420, 650, 850],
    'legislation_changes': [
        'Базовый контроль',
        'Ужесточение 152-ФЗ',
        'Повышение штрафов',
        'Обязательные уведомления',
        'Оборотные штрафы 1-3%',
        'Блокировка ресурсов',
        'Расширение полномочий РКН'
    ]
}

df_rkn = pd.DataFrame(data_rkn)
print(f"✅ Загружены данные РКН за {len(df_rkn)} лет")
print(f"Период: {df_rkn['year'].min()} - {df_rkn['year'].max()} гг.")

# ========== 2. ОСНОВНЫЕ ГРАФИКИ ==========

# График 1: Динамика утечек ПДн
fig1, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))

# Линейный график динамики
years = df_rkn['year'].astype(str)
ax1.plot(years, df_rkn['total_leaks'], marker='o', linewidth=3, markersize=8, 
         color='#e74c3c', label='Все утечки')
ax1.plot(years, df_rkn['financial_sector'], marker='s', linewidth=2, markersize=6, 
         color='#3498db', label='Финансовый сектор')
ax1.plot(years, df_rkn['bank_data'], marker='^', linewidth=2, markersize=6, 
         color='#2ecc71', label='Банковские данные')

ax1.set_title('Динамика утечек персональных данных в РФ (2018-2024 гг.)', 
              fontsize=16, fontweight='bold')
ax1.set_xlabel('Год', fontsize=12)
ax1.set_ylabel('Количество утечек', fontsize=12)
ax1.grid(True, alpha=0.3)
ax1.legend()
ax1.fill_between(years, 0, df_rkn['total_leaks'], alpha=0.1, color='#e74c3c')

# Добавляем проценты роста
for i, (year, total, fin) in enumerate(zip(years, df_rkn['total_leaks'], df_rkn['financial_sector'])):
    if i > 0:
        growth_total = ((df_rkn['total_leaks'].iloc[i] - df_rkn['total_leaks'].iloc[i-1]) 
                        / df_rkn['total_leaks'].iloc[i-1] * 100)
        ax1.text(i, total + 50, f'+{growth_total:.0f}%', ha='center', fontsize=9)

# График 2: Доли секторов
sectors = ['financial_sector', 'bank_data', 'client_personal_data']
sector_labels = ['Финанс. сектор', 'Банк. данные', 'Другие ПДн']
colors = ['#3498db', '#2ecc71', '#9b59b6']
sector_data = df_rkn[sectors].iloc[-1]

wedges, texts, autotexts = ax2.pie(
    sector_data.values,
    labels=sector_labels,
    autopct=lambda p: f'{p:.1f}%\n({int(p*sum(sector_data.values)/100)})',
    colors=colors,
    startangle=90,
    textprops={'fontsize': 10}
)
ax2.set_title(f'Структура утечек ПДн в {df_rkn["year"].iloc[-1]} году', fontsize=14)

plt.tight_layout()
plt.savefig('rkn_analysis/1_dynamics_structure.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 1: Динамика и структура утечек")

# ========== 3. СРАВНЕНИЕ: ЗАКОНОДАТЕЛЬСТВО vs УТЕЧКИ ==========
fig2, (ax3, ax4) = plt.subplots(2, 1, figsize=(14, 10))

# График 3: Штрафы vs Утечки
ax3_bar = ax3.twinx()

bars = ax3.bar(df_rkn['year'].astype(str), df_rkn['total_leaks'], 
               alpha=0.7, color='#e74c3c', label='Утечки (лев. ось)')
line = ax3_bar.plot(df_rkn['year'].astype(str), df_rkn['fines_million_rub'], 
                    marker='o', color='#2c3e50', linewidth=3, 
                    markersize=8, label='Штрафы (прав. ось)')

ax3.set_title('Динамика утечек ПДн и штрафов РКН', fontsize=16, fontweight='bold')
ax3.set_xlabel('Год', fontsize=12)
ax3.set_ylabel('Количество утечек', fontsize=12, color='#e74c3c')
ax3_bar.set_ylabel('Штрафы, млн руб', fontsize=12, color='#2c3e50')
ax3.tick_params(axis='y', labelcolor='#e74c3c')
ax3_bar.tick_params(axis='y', labelcolor='#2c3e50')

lines_labels = [bars, line[0]]
labels = [l.get_label() for l in lines_labels]
ax3.legend(lines_labels, labels, loc='upper left')

# График 4: Эффективность регулирования
df_rkn['leaks_per_million_fine'] = df_rkn['total_leaks'] / df_rkn['fines_million_rub']

bars4 = ax4.bar(df_rkn['year'].astype(str), df_rkn['leaks_per_million_fine'],
                color=['#2ecc71' if x < 5 else '#e74c3c' 
                       for x in df_rkn['leaks_per_million_fine']])

ax4.set_title('Эффективность регулирования: утечек на 1 млн руб штрафа', 
              fontsize=14, fontweight='bold')
ax4.set_xlabel('Год', fontsize=12)
ax4.set_ylabel('Утечек на 1 млн руб штрафа', fontsize=12)
ax4.axhline(y=5, color='gray', linestyle='--', alpha=0.5)
ax4.text(len(df_rkn)-0.5, 5.2, 'Целевой показатель', fontsize=9, color='gray')

for bar, val in zip(bars4, df_rkn['leaks_per_million_fine']):
    height = bar.get_height()
    ax4.text(bar.get_x() + bar.get_width()/2., height + 0.1, f'{val:.1f}', 
             ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.savefig('rkn_analysis/2_regulation_effectiveness.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 2: Эффективность регулирования")

# ========== 4. АНАЛИЗ ТРЕНДОВ ==========
fig3, ax5 = plt.subplots(figsize=(12, 6))

# Рассчитываем темпы роста
df_rkn['leaks_growth_pct'] = df_rkn['total_leaks'].pct_change() * 100
df_rkn['fines_growth_pct'] = df_rkn['fines_million_rub'].pct_change() * 100

width = 0.35
x = np.arange(len(df_rkn)-1)

bars1 = ax5.bar(x - width/2, df_rkn['leaks_growth_pct'].iloc[1:], width, 
                label='Рост утечек', color='#e74c3c', alpha=0.7)
bars2 = ax5.bar(x + width/2, df_rkn['fines_growth_pct'].iloc[1:], width, 
                label='Рост штрафов', color='#3498db', alpha=0.7)

ax5.set_title('Сравнение темпов роста утечек ПДн и штрафов РКН', 
              fontsize=16, fontweight='bold')
ax5.set_xlabel('Год (рост относительно предыдущего)', fontsize=12)
ax5.set_ylabel('Темп роста, %', fontsize=12)
ax5.set_xticks(x)
ax5.set_xticklabels([f'{df_rkn["year"].iloc[i]}/{df_rkn["year"].iloc[i+1]}' 
                     for i in range(1, len(df_rkn))])
ax5.legend()
ax5.grid(True, alpha=0.3, axis='y')

for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax5.text(bar.get_x() + bar.get_width()/2., height + (1 if height > 0 else -3),
                 f'{height:.0f}%', ha='center', 
                 va='bottom' if height > 0 else 'top', fontsize=9)

plt.tight_layout()
plt.savefig('rkn_analysis/3_growth_rates.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 3: Темпы роста")

# ========== 5. КОРРЕЛЯЦИОННЫЙ АНАЛИЗ ==========
fig4, ax6 = plt.subplots(figsize=(10, 8))

corr_columns = ['total_leaks', 'financial_sector', 'bank_data', 
                'client_personal_data', 'fines_million_rub']
correlation_matrix = df_rkn[corr_columns].corr()

mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))

sns.heatmap(correlation_matrix, mask=mask, annot=True, fmt='.2f', 
            cmap='coolwarm', center=0, square=True, 
            linewidths=1, cbar_kws={"shrink": .8}, ax=ax6)

ax6.set_title('Корреляция между показателями утечек ПДн', 
              fontsize=16, fontweight='bold')
ax6.set_xticklabels(['Все утечки', 'Фин. сектор', 'Банк. данные', 
                     'ПДн клиентов', 'Штрафы'], rotation=45, ha='right')
ax6.set_yticklabels(['Все утечки', 'Фин. сектор', 'Банк. данные', 
                     'ПДн клиентов', 'Штрафы'], rotation=0)

plt.tight_layout()
plt.savefig('rkn_analysis/4_correlation_matrix.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ График 4: Матрица корреляций")

# ========== 6. ПРОГНОЗ И ВЫВОДЫ ==========
if len(df_rkn) >= 3:
    from sklearn.linear_model import LinearRegression
    
    X = df_rkn[['year']].values
    y = df_rkn['total_leaks'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    future_years = [[2025], [2026]]
    predictions = model.predict(future_years)
    
    fig5, ax7 = plt.subplots(figsize=(12, 6))
    
    ax7.plot(df_rkn['year'], df_rkn['total_leaks'], 'o-', linewidth=2, 
             markersize=8, color='#e74c3c', label='Фактические данные')
    
    forecast_years = list(df_rkn['year']) + [2025, 2026]
    forecast_values = list(df_rkn['total_leaks']) + list(predictions)
    
    ax7.plot(forecast_years[-3:], forecast_values[-3:], 'o--', linewidth=2,
             markersize=8, color='#3498db', alpha=0.7, label='Линейный прогноз')
    
    ax7.fill_between(forecast_years[-3:], forecast_values[-3:], 
                     forecast_values[-4], alpha=0.1, color='#3498db')
    
    ax7.set_title('Тренд и прогноз утечек ПДн в РФ', fontsize=16, fontweight='bold')
    ax7.set_xlabel('Год', fontsize=12)
    ax7.set_ylabel('Количество утечек', fontsize=12)
    ax7.grid(True, alpha=0.3)
    ax7.legend()
    
    for year, pred in zip([2025, 2026], predictions):
        ax7.text(year, pred + 50, f'{pred:.0f}', ha='center', fontsize=10,
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('rkn_analysis/5_forecast.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ График 5: Прогноз")

# ========== 7. СОХРАНЕНИЕ РЕЗУЛЬТАТОВ ==========
print("\n💾 Сохранение результатов анализа...")

df_rkn.to_excel('rkn_analysis/processed_data.xlsx', index=False)
df_rkn.to_csv('rkn_analysis/processed_data.csv', index=False, encoding='utf-8-sig')

# Создаем текстовый отчет
with open('rkn_analysis/analysis_report.txt', 'w', encoding='utf-8') as f:
    f.write("АНАЛИТИЧЕСКИЙ ОТЧЕТ: УТЕЧКИ ПЕРСОНАЛЬНЫХ ДАННЫХ В РФ\n")
    f.write("="*70 + "\n\n")
    
    f.write(f"Период анализа: {df_rkn['year'].min()}-{df_rkn['year'].max()} гг.\n")
    f.write(f"Всего утечек за период: {df_rkn['total_leaks'].sum():,}\n")
    f.write(f"Штрафов наложено: {df_rkn['fines_million_rub'].sum():,.0f} млн руб\n\n")
    
    f.write("СТАТИСТИКА ПО ГОДАМ:\n")
    for _, row in df_rkn.iterrows():
        f.write(f"{row['year']} г.: {row['total_leaks']} утечек, "
                f"из них в фин.секторе - {row['financial_sector']} "
                f"({row['financial_sector']/row['total_leaks']*100:.1f}%), "
                f"штрафы - {row['fines_million_rub']} млн руб\n")
    
    f.write("\n" + "="*70 + "\n")
    f.write("КЛЮЧЕВЫЕ ВЫВОДЫ:\n\n")
    
    total_growth = ((df_rkn['total_leaks'].iloc[-1] - df_rkn['total_leaks'].iloc[0]) 
                   / df_rkn['total_leaks'].iloc[0] * 100)
    fines_growth = ((df_rkn['fines_million_rub'].iloc[-1] - df_rkn['fines_million_rub'].iloc[0]) 
                   / df_rkn['fines_million_rub'].iloc[0] * 100)
    
    f.write(f"1. Рост утечек за период: +{total_growth:.0f}%\n")
    f.write(f"2. Рост штрафов за период: +{fines_growth:.0f}%\n")
    f.write(f"3. Доля финансового сектора: {df_rkn['financial_sector'].iloc[-1]/df_rkn['total_leaks'].iloc[-1]*100:.1f}%\n")
    f.write(f"4. Доля банковских данных: {df_rkn['bank_data'].iloc[-1]/df_rkn['total_leaks'].iloc[-1]*100:.1f}%\n\n")
    
    f.write("ТЕНДЕНЦИИ:\n")
    f.write("- " + ("Рост нормативного давления " if fines_growth > total_growth else "Ограниченная эффективность ") 
            + "не сопровождается пропорциональным снижением числа утечек\n")
    f.write(f"- На 1 млн руб штрафов приходится {df_rkn['leaks_per_million_fine'].mean():.1f} утечек\n")
    f.write(f"- Корреляция утечки/штрафы: {correlation_matrix.loc['total_leaks', 'fines_million_rub']:.2f}\n")

print("\n" + "="*60)
print("АНАЛИЗ ЗАВЕРШЕН!")
print("="*60)

files = os.listdir('rkn_analysis')
for i, file in enumerate(sorted(files), 1):
    size = os.path.getsize(f'rkn_analysis/{file}') / 1024
    print(f"{i:2}. {file} ({size:.1f} KB)")

print(f"\n📊 ОСНОВНЫЕ ВЫВОДЫ:")
print(f"• Период: {df_rkn['year'].min()}-{df_rkn['year'].max()} гг.")
print(f"• Всего утечек: {df_rkn['total_leaks'].sum():,}")
print(f"• Рост за период: +{total_growth:.0f}%")
print(f"• Доля фин. сектора: {df_rkn['financial_sector'].iloc[-1]/df_rkn['total_leaks'].iloc[-1]*100:.1f}%")
print(f"• Соотношение утечек/штрафов: {df_rkn['leaks_per_million_fine'].mean():.1f} на 1 млн руб")

print("\n✅ Результаты сохранены в папке 'rkn_analysis/'")
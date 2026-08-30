import matplotlib.pyplot as plt
import numpy as np
import os

# Dados e Eixos
categories = [
    'Data Science\n& EDA', 
    'Statistical\nInference', 
    'Machine\nLearning', 
    'Backend & APIs\n(FastAPI)', 
    'Networks &\nInfra (Linux)', 
    'Databases\n& SQL'
]
values = [9.0, 8.5, 7.5, 8.0, 8.5, 7.5]
values += values[:1]

N = len(categories)
angles = [n / float(N) * 2 * np.pi for n in range(N)]
angles += angles[:1]

# Gráfico Dark
fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True), facecolor='none')
ax.set_facecolor('none')

ax.plot(angles, values, color='#FDBA74', linewidth=2.5, linestyle='solid')
ax.fill(angles, values, color='#FDBA74', alpha=0.25)

ax.set_theta_offset(np.pi / 2)
ax.set_theta_direction(-1)
plt.xticks(angles[:-1], categories, color='#FDBA74', size=11, weight='bold')

ax.set_rlabel_position(0)
plt.yticks([2, 4, 6, 8, 10], ["", "", "", "", ""], color="none")
plt.ylim(0, 10)
ax.spines['polar'].set_color('rgba(255,255,255,0.2)')
ax.grid(color='rgba(255,255,255,0.15)', linestyle='--', linewidth=0.8)

os.makedirs('assets', exist_ok=True)
plt.savefig('assets/radar-dark.svg', transparent=True, bbox_inches='tight')
plt.close()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency

# 1. Crear la tabla de contingencia (Observed Frequencies)
data = np.array([[60, 40], [40, 80]])
index = ['Riparian', 'Terrestrial']
columns = ['Strain X', 'Strain Y']
df = pd.DataFrame(data, index=index, columns=columns)

# 2. Ejecutar la prueba de Chi-cuadrado
chi2, p, dof, expected = chi2_contingency(df)

print(f"Chi-square Statistic: {chi2:.2f}")
print(f"P-value: {p:.4f}")
print(f"Degrees of Freedom: {dof}")
print("\nExpected Frequencies Table:")
print(pd.DataFrame(expected, index=index, columns=columns))

# 3. Visualización: Heatmap de Frecuencias Observadas
plt.figure(figsize=(8, 6))
sns.heatmap(df, annot=True, cmap='YlGnBu', fmt='g', cbar_kws={'label': 'Infection Count'})
plt.title('Observed Frequencies: Habitat vs. Viral Strain')
plt.xlabel('Viral Strain')
plt.ylabel('Habitat Type')

import os

# Obtener la ruta de la carpeta donde está guardado este script
current_dir = os.path.dirname(os.path.abspath(__file__))
save_path = os.path.join(current_dir, 'chi_square_heatmap.png')

# Guardar la gráfica con la ruta completa
plt.savefig(save_path)
print(f"\n✅ Graph successfully saved at: {save_path}")
plt.show()
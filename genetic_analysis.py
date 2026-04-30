import numpy as np
import pandas as pd
from scipy.stats import pearsonr

def mendelian_analysis():
    print("=== Mendelian Genetic Correlation Tool ===")
    
    # 1. Параметры популяции
    n_samples = 1000
    generation = "F2"
    
    # 2. Моделируем 3 маркера (A, B, C)
    # По закону Менделя в F2 распределение генотипов 1:2:1 
    # (AA: 25%, Aa: 50%, aa: 25%)
    data = {}
    markers = ['Marker_A', 'Marker_B', 'Marker_C']
    
    for marker in markers:
        # Генерируем генотипы (0=aa, 1=Aa, 2=AA)
        genotypes = np.random.choice([0, 1, 2], size=n_samples, p=[0.25, 0.5, 0.25])
        data[marker] = genotypes

    # 3. Моделируем признак (Phenotype)
    # Пусть признак проявляется только при наличии доминантного аллеля в Marker_A (3:1)
    phenotype = []
    for g in data['Marker_A']:
        if g >= 1: # Доминантное проявление (AA или Aa)
            phenotype.append(1)
        else:      # Рецессивное (aa)
            phenotype.append(0)
    
    data['Phenotype'] = phenotype
    df = pd.DataFrame(data)

    # 4. Проверка расщепления
    dom_count = df['Phenotype'].sum()
    rec_count = n_samples - dom_count
    print(f"Total samples: {n_samples}")
    print(f"F2 Splitting -> Dominant: {dom_count}, Recessive: {rec_count}")
    print(f"Actual Ratio: {dom_count/rec_count:.2f}:1 (Ideal Mendel is 3:1)")
    print("-" * 40)

    # 5. Корреляционный анализ
    print("Correlation with Phenotype:")
    for marker in markers:
        corr, p_val = pearsonr(df[marker], df['Phenotype'])
        status = "SIGNIFICANT" if p_val < 0.05 else "NOISE"
        print(f"{marker}: R={corr:.3f}, p-value={p_val:.4f} [{status}]")

if __name__ == "__main__":
    mendelian_analysis()
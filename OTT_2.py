import numpy as np

# --- Вхідні дані ---
S_in = np.array([1, 0, 0, -1])  # твій варіант
S_out_target = np.array([1, -0.995, 0, -0.105])

# кути (в градусах)
alpha1 = 0
alpha2 = -21
alpha3 = 0

# переведення в радіани
a1 = np.deg2rad(alpha1)
a2 = np.deg2rad(alpha2)
a3 = np.deg2rad(alpha3)

# --- Матриця Мюллера для λ/4 ---
def M_qwp(alpha):
    return np.array([
        [1, 0, 0, 0],
        [0, np.cos(2*alpha)**2, np.sin(2*alpha)*np.cos(2*alpha), -np.sin(2*alpha)],
        [0, np.sin(2*alpha)*np.cos(2*alpha), np.sin(2*alpha)**2, np.cos(2*alpha)],
        [0, np.sin(2*alpha), -np.cos(2*alpha), 0]
    ])

# --- Матриця Мюллера для λ/2 ---
def M_hwp(alpha):
    return np.array([
        [1, 0, 0, 0],
        [0, np.cos(4*alpha), np.sin(4*alpha), 0],
        [0, np.sin(4*alpha), -np.cos(4*alpha), 0],
        [0, 0, 0, -1]
    ])

# --- Розрахунок ---
S_calc = M_qwp(a3) @ M_hwp(a2) @ M_qwp(a1) @ S_in

# --- Вивід ---
print("Розрахований S_out:")
print(np.array2string(S_calc, separator=' '))

print("\nЗаданий S_out:")
print(np.array2string(S_out_target, separator=' '))

# --- Похибка ---
error = np.abs(S_calc - S_out_target)
print("\nПохибка:")
print(np.array2string(error, separator=' '))</content>
<parameter name="filePath">C:\Users\Admin\Desktop\RIK\OTT_2\OTT_2.py
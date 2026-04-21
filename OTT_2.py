import numpy as np

# --- Вхідні данні ---
S_in = np.array([1, 0, 0, -1])
S_expected = np.array([1, -0.995, 0, -0.105])

# кути 
alpha1 = 0
alpha2 = 24.005
alpha3 = 90

# радіани
a1 = np.deg2rad(alpha1)
a2 = np.deg2rad(alpha2)
a3 = np.deg2rad(alpha3)

# --- Матриця оберту ---
def R(theta):
    return np.array([
        [1, 0, 0, 0],
        [0, np.cos(2*theta), np.sin(2*theta), 0],
        [0, -np.sin(2*theta), np.cos(2*theta), 0],
        [0, 0, 0, 1]
    ])

def M_QWP(theta):
    M = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
        [0, 0, -1, 0]
    ])
    return R(-theta) @ M @ R(theta)

def M_HWP(theta):
    M = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, -1, 0],
        [0, 0, 0, -1]
    ])
    return R(-theta) @ M @ R(theta)

# --- Розрахунок ---
S_out_calc = M_QWP(a3) @ M_HWP(a2) @ M_QWP(a1) @ S_in

# --- Похибка ---
abs_error = np.abs(S_out_calc - S_expected)

# Щоб уникнути ділення на нуль
relative_error = np.zeros_like(abs_error)
for i in range(len(S_expected)):
    if S_expected[i] != 0:
        relative_error[i] = abs_error[i] / abs(S_expected[i])
    else:
        relative_error[i] = abs_error[i]

# --- Вивід ---
print("Результат розрахунку:")
print(np.round(S_out_calc, 6))

print("\nОчікуванний результат:")
print(S_expected)

print("\nПохибка:")
print(np.round(abs_error, 6))

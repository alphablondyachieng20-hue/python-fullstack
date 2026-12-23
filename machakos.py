import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# 1. Load the dataset we created earlier
df = pd.read_csv("malaria_data.csv")
df['Malaria_Cases'] = df['Malaria_Cases'].fillna(0)

# --- CHALLENGE 1: Filter for Machakos ---
machakos_df = df[df['County'] == 'Machakos'] # Change the ???

# --- CHALLENGE 2: Change the Beta (transmission rate) ---
def malaria_model(t, y, beta):
    S, I = y
    dS = -beta * S * I
    dI = beta * S * I
    return [dS, dI]

total_pop = 1000
initial_cases = machakos_df['Malaria_Cases'].iloc[0]
y0 = [total_pop - initial_cases, initial_cases]

t_span = (0, 30)
t_eval = np.linspace(0, 30, 30)

beta_estimate = 0.01 # Change this to 0.01
sol = solve_ivp(malaria_model, t_span, y0, args=(beta_estimate,), t_eval=t_eval)

# --- CHALLENGE 3 & 4: Plotting ---
plt.figure(figsize=(10, 6))

# Change 'red' to 'green'
plt.scatter(machakos_df['Date'], machakos_df['Malaria_Cases'], color='green', label='Actual Data (Machakos)')

# Leave the model line as blue
plt.plot(machakos_df['Date'], sol.y[1], color='blue', linestyle='--', label='Model Prediction')

# Change the title
plt.title('Malaria Outbreak in Machakos', fontsize=14)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Number of Infected Cases', fontsize=12)
plt.xticks(rotation=45)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()
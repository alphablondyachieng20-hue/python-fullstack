import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# ==========================================
# PART 1: Create a Synthetic Dataset (CSV)
# ==========================================
# We simulate 30 days of data for Nairobi and Machakos
np.random.seed(42) # For reproducible random numbers
days = pd.date_range(start="2023-01-01", periods=30)
counties = ["Nairobi", "Machakos"]

data = []
for day in days:
    for county in counties:
        # Nairobi has slightly higher cases on average
        base_cases = 50 if county == "Nairobi" else 30
        cases = base_cases + np.random.randint(-10, 20)
        
        # Introduce some missing data (like real life!)
        if np.random.rand() < 0.1: # 10% chance of missing data
            cases = None
            
        data.append({"Date": day, "County": county, "Malaria_Cases": cases})

df = pd.DataFrame(data)
df.to_csv("malaria_data.csv", index=False) # Save to CSV
print("✅ Dataset 'malaria_data.csv' created successfully.\n")


# ==========================================
# PART 2: Load and Clean Data (pandas)
# ==========================================
print("--- Loading Data ---")
df = pd.read_csv("malaria_data.csv")
print(df.head(), "\n")

print("--- Checking for Missing Values ---")
print(df.isna().sum(), "\n")

print("--- Cleaning Data (Filling missing values with 0) ---")
# We fill missing cases with 0 for this example
df['Malaria_Cases'] = df['Malaria_Cases'].fillna(0)
print(df.isna().sum(), "\n")

print("--- Filtering for Nairobi ---")
nairobi_df = df[df['County'] == 'Nairobi']
print(nairobi_df.head(), "\n")


# ==========================================
# PART 3: Mathematical Modeling (scipy)
# ==========================================
# Let's pretend Nairobi's cases follow an SI model (Susceptible-Infected)
# We will fit a simple curve to the real data.
def malaria_model(t, y, beta):
    # y[0] is Susceptible, y[1] is Infected
    S, I = y
    dS = -beta * S * I
    dI = beta * S * I
    return [dS, dI]

# Initial conditions based on our data
# We assume a population of 1000 for this model
total_pop = 1000
initial_cases = nairobi_df['Malaria_Cases'].iloc[0]
y0 = [total_pop - initial_cases, initial_cases]

# Time span (30 days)
t_span = (0, 30)
t_eval = np.linspace(0, 30, 30)

# Let's pick a transmission rate (beta) that makes the curve look somewhat like our data
beta_estimate = 0.005 
sol = solve_ivp(malaria_model, t_span, y0, args=(beta_estimate,), t_eval=t_eval)


# ==========================================
# PART 4: Visualization (matplotlib)
# ==========================================
plt.figure(figsize=(10, 6))

# 1. Plot the REAL data (Scatter plot)
plt.scatter(nairobi_df['Date'], nairobi_df['Malaria_Cases'], color='red', label='Actual Data (Nairobi)')

# 2. Plot the MODEL prediction (Line plot)
# Note: We use the day index (0 to 29) to match the model's t_eval
plt.plot(nairobi_df['Date'], sol.y[1], color='blue', linestyle='--', label='Model Prediction')

# Formatting the plot
plt.title('Malaria Outbreak in Nairobi: Actual Data vs Model', fontsize=14)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Number of Infected Cases', fontsize=12)
plt.xticks(rotation=45) # Rotate dates so they don't overlap
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Show it!
plt.show()
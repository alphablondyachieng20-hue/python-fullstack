import numpy as np
import matplotlib.pyplot as plt

def slope(x, y):
    # This is your MATLAB 'slope' function
    return -1.2 * y + 7 * np.exp(-0.3 * x)

def mod_euler():
    # Setup initial values
    x0, xn, h = 0, 2.5, 0.125
    
    # Calculate N (cast to int to use in range)
    N = int((xn - x0) / h)
    
    # Initialize arrays (Python lists to match MATLAB's dynamic sizing)
    x = [0] * (N + 1)
    y = [0] * (N + 1)
    exact_sol = [0] * (N + 1)
    
    # Set initial conditions
    x[0] = x0
    y[0] = 3
    
    # Modified Euler Loop
    for i in range(N):
        x[i+1] = x[i] + h
        
        # Predictor (Euler step)
        y_e = y[i] + h * slope(x[i], y[i])
        
        # Corrector (Modified Euler step)
        y[i+1] = y[i] + 0.5 * h * (slope(x[i], y[i]) + slope(x[i+1], y_e))
        
    # Calculate exact solution
    for j in range(N + 1):
        exact_sol[j] = (70/9) * np.exp(-0.3 * x[j]) - (43/9) * np.exp(-1.2 * x[j])

    # Print the arrays to the console (like MATLAB's x; exactSol;)
    print("x values:\n", np.round(x, 3))
    print("\nExact Solution:\n", np.round(exact_sol, 3))
    
    # Plotting
    plt.figure(figsize=(10, 6))
    # '--*' means dashed line with star markers, 'b' means blue line
    plt.plot(x, y, '--*', label='Modified Euler')
    plt.plot(x, exact_sol, 'b', label='Exact Solution')
    
    # Add titles and legends
    plt.title('Modified Euler Method vs Exact Solution')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid(True)
    
    # Show the plot
    plt.show()

# Run the function
if __name__ == "__main__":
    mod_euler()
    
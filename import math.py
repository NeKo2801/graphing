import math
import numpy as np
import matplotlib.pyplot as plt
 
# Evaluate at π = 180°
print("sin(π) =", round(math.sin(math.radians(180)), 2))
print("cos(π) =", round(math.cos(math.radians(180)), 2))
print("tan(π) =", round(math.tan(math.radians(180)), 2))
 
# Plot sin, cos, tan from 0 to 120 degrees
deg = np.linspace(0, 120, 1000)
rad = np.radians(deg)
 
tan_vals = np.tan(rad)
tan_vals[np.abs(tan_vals) > 10] = np.nan  # clip tan near 90°
 
plt.plot(deg, np.sin(rad), label="sin")
plt.plot(deg, np.cos(rad), label="cos")
plt.plot(deg, tan_vals,    label="tan", linestyle="--")
 
plt.title("sin, cos, tan (0° to 120°)")
plt.xlabel("Degrees")
plt.ylabel("Value")
plt.legend()
plt.grid(True)
plt.ylim(-3, 3)
plt.show()
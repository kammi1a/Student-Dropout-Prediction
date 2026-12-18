import pandas as pd
import matplotlib.pyplot as plt

results = pd.read_csv("models/results.csv")

print(results)

results.set_index("Model").plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Model Performance Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.legend(loc="lower right")
plt.tight_layout()

plt.savefig("charts/model_comparison.png")
plt.show()
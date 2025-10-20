import pandas as pd
from sklearn.cluster import KMeans
import os

# Define file paths relative to the current script's location
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(ROOT_DIR, '..', '1_Data_Input', 'level_performance_metrics.csv')
OUTPUT_PATH = os.path.join(ROOT_DIR, '..', '3_LLM_Output_and_Report', 'clustered_data_for_llm.txt')

# --- 1. Load Data and Select Features ---
df = pd.read_csv(DATA_PATH)
features = df[['Fail_Rate_Pct', 'Avg_Attempts']]
X = features.values

# --- 2. Perform K-Means Clustering ---
# We use 3 clusters: Easy, Medium, and Struggle/Churn Zone.
NUM_CLUSTERS = 3
# suppress future warning for n_init
kmeans = KMeans(n_clusters=NUM_CLUSTERS, random_state=42, n_init='auto') 
df['Cluster'] = kmeans.fit_predict(X)

# Assign readable names to clusters based on their overall difficulty
cluster_means = df.groupby('Cluster')[['Fail_Rate_Pct', 'Avg_Attempts']].mean().sum(axis=1)
cluster_names_map = {}
sorted_clusters = cluster_means.sort_values(ascending=True).index.tolist()

if len(sorted_clusters) >= 3:
    cluster_names_map[sorted_clusters[0]] = "Easy Zone"
    cluster_names_map[sorted_clusters[1]] = "Medium Zone"
    cluster_names_map[sorted_clusters[2]] = "Struggle Zone"

df['Difficulty_Cluster'] = df['Cluster'].map(cluster_names_map)

# --- 3. Prepare Structured Output for LLM ---
struggle_data = df[df['Difficulty_Cluster'] == 'Struggle Zone']

output_text = (
    "--- CLUSTERED LEVEL DIFFICULTY DATA ---\n\n"
    "The clustering analysis identified the following levels as the 'Struggle Zone'.\n"
    "These levels have the highest combined Fail Rate and Average Attempts, indicating major player friction (potential churn).\n\n"
    "**LEVELS REQUIRING IMMEDIATE BALANCING TWEAKS:**\n\n"
)

# CORRECTED LOOP: Iterate and format data for the LLM
for index, row in struggle_data.iterrows():
    output_text += f"Level {row['Level_ID']}:\n"
    output_text += f"  - Fail Rate: {row['Fail_Rate_Pct']:.1f}%\n"
    output_text += f"  - Avg Attempts: {row['Avg_Attempts']:.1f}\n"
    output_text += f"  - Context: {row['Avg_Time_Per_Session_s']:.0f}s Avg Session Time (High engagement but failure)\n"
    output_text += "\n"

output_text += "--- END OF DATA ---\n"

# Save the structured text
with open(OUTPUT_PATH, 'w') as f:
    f.write(output_text)

print(f"✅ Clustering complete. Data for LLM saved to: {OUTPUT_PATH}")

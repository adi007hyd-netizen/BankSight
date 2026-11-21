import pickle

print("Loading BankSight Model...")

with open("BankSight_RandomForest.pkl", "rb") as file:
    artifact = pickle.load(file)

model = artifact["pipeline"]

print("\nBankSight Model Loaded Successfully!")
print("Model Name:", artifact["model_name"])
print("Number of Features:", len(artifact["feature_columns"]))
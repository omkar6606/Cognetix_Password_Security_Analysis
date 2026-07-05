"""
==========================================================
Password Security Analysis & Policy Design
Cognetix Technology Cyber Security Internship

Author : Omkar Shinde
Language : Python 3
==========================================================
"""

# ==========================================================
# Import Required Libraries
# ==========================================================

import pandas as pd
import bcrypt
import matplotlib.pyplot as plt
import seaborn as sns
import re
from pathlib import Path

# ==========================================================
# Project Paths
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "sample_passwords.csv"

REPORT_PATH = BASE_DIR / "reports"

OUTPUT_PATH = BASE_DIR / "sample_output.csv"

REPORT_PATH.mkdir(exist_ok=True)

# ==========================================================
# Load Dataset
# ==========================================================

print("=" * 60)
print("PASSWORD SECURITY ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_PATH)

print("\nDataset Loaded Successfully.")
print(f"Total Passwords : {len(df)}")

# ==========================================================
# Password Strength Scoring Function
# ==========================================================

def password_score(password):

    score = 0

    # Length Check
    if len(password) >= 12:
        score += 1

    # Uppercase Letter
    if re.search(r"[A-Z]", password):
        score += 1

    # Lowercase Letter
    if re.search(r"[a-z]", password):
        score += 1

    # Numeric Character
    if re.search(r"\d", password):
        score += 1

    # Special Character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\[\]]", password):
        score += 1

    return score


df["Score"] = df["password"].apply(password_score)

# ==========================================================
# Password Classification
# ==========================================================

def classify(score):

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Moderate"

    else:
        return "Strong"


df["Strength"] = df["Score"].apply(classify)

# ==========================================================
# Password Length
# ==========================================================

df["Length"] = df["password"].apply(len)

# ==========================================================
# Detect Password Reuse
# ==========================================================

reused_passwords = df[df.duplicated("password", keep=False)]

reuse_frequency = df["password"].value_counts()

reuse_frequency = reuse_frequency[reuse_frequency > 1]

# ==========================================================
# BCrypt Password Hashing
# ==========================================================

def hash_password(password):

    return bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()


df["Hashed Password"] = df["password"].apply(hash_password)

# ==========================================================
# Export CSV
# ==========================================================

comparison = df[
    [
        "password",
        "Score",
        "Strength",
        "Hashed Password"
    ]
]

comparison.to_csv(
    OUTPUT_PATH,
    index=False
)

print("\nAnalysis CSV Saved Successfully.")

# ==========================================================
# Dataset Information
# ==========================================================

print("\n")
print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

print(df.info())

print("\nMissing Values\n")

print(df.isnull().sum())

# ==========================================================
# Password Strength Summary
# ==========================================================

print("\n")
print("=" * 60)
print("PASSWORD STRENGTH SUMMARY")
print("=" * 60)

print(df["Strength"].value_counts())

# ==========================================================
# Reused Passwords
# ==========================================================

print("\n")
print("=" * 60)
print("REUSED PASSWORDS")
print("=" * 60)

print(reused_passwords.sort_values("password"))

# ==========================================================
# Password Reuse Frequency
# ==========================================================

print("\n")
print("=" * 60)
print("PASSWORD REUSE FREQUENCY")
print("=" * 60)

print(reuse_frequency)

# ==========================================================
# Graph 1
# Password Strength Distribution
# ==========================================================

plt.figure(figsize=(8,5))

df["Strength"].value_counts().plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Password Strength Distribution")
plt.xlabel("Strength Category")
plt.ylabel("Number of Passwords")

plt.tight_layout()

plt.savefig(REPORT_PATH / "password_strength_distribution.png")

plt.close()

# ==========================================================
# Graph 2
# Password Score Distribution
# ==========================================================

plt.figure(figsize=(8,5))

df["Score"].value_counts().sort_index().plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Password Score Distribution")
plt.xlabel("Password Score")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig(REPORT_PATH / "password_score_distribution.png")

plt.close()

# ==========================================================
# Graph 3
# Password Length vs Score
# ==========================================================

plt.figure(figsize=(8,5))

plt.scatter(
    df["Length"],
    df["Score"]
)

plt.title("Password Length vs Strength Score")
plt.xlabel("Password Length")
plt.ylabel("Strength Score")

plt.grid(True)

plt.tight_layout()

plt.savefig(REPORT_PATH / "password_length_vs_score.png")

plt.close()

# ==========================================================
# Graph 4
# Password Reuse Frequency
# ==========================================================

plt.figure(figsize=(10,5))

reuse_frequency.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Password Reuse Frequency")
plt.xlabel("Password")
plt.ylabel("Occurrences")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(REPORT_PATH / "password_reuse_frequency.png")

plt.close()

# ==========================================================
# Final Summary
# ==========================================================

print("\n")
print("=" * 60)
print("PASSWORD SECURITY ANALYSIS COMPLETED")
print("=" * 60)

print(f"Total Passwords Analysed : {len(df)}")

print(f"Weak Passwords : {(df['Strength']=='Weak').sum()}")

print(f"Moderate Passwords : {(df['Strength']=='Moderate').sum()}")

print(f"Strong Passwords : {(df['Strength']=='Strong').sum()}")

print(f"Reused Passwords : {len(reused_passwords)}")

print("\nAverage Password Score :", round(df["Score"].mean(),2))

print("Maximum Score :", df["Score"].max())

print("Minimum Score :", df["Score"].min())

print("\nGraphs Saved Successfully.")

print("CSV Exported Successfully.")

print("\nProject Completed Successfully.")
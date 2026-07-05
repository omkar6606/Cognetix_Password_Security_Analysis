# 🔐 Password Security Analysis & Policy Design

> **Cognetix Technology – Cyber Security Internship Project**

A Python-based cybersecurity project that evaluates password strength, detects password reuse, demonstrates secure password hashing using **BCrypt**, and proposes an enterprise-grade password security policy.

---

## 📌 Project Overview

Weak and reused passwords remain one of the leading causes of cybersecurity incidents. This project analyzes a dataset of passwords to identify weak credentials, detect password reuse, securely hash passwords using BCrypt, and generate statistical insights with graphical visualizations.

The project also includes a comprehensive **Enterprise Password Policy Report** describing best practices for password management in modern organizations.

---

## 🎯 Objectives

- Analyze password strength using predefined security rules.
- Categorize passwords as Weak, Moderate, or Strong.
- Detect reused passwords within the dataset.
- Demonstrate secure password hashing using BCrypt.
- Compare plaintext and hashed passwords.
- Generate graphical reports for password analysis.
- Design an enterprise-grade password security policy.

---

# 📂 Project Structure

```
Cognetix_Password_Security_Project
│
├── data
│   └── sample_passwords.csv
│
├── notebooks
│   └── password_analysis.ipynb
│
├── scripts
│   └── password_analysis.py
│
├── reports
│   ├── Enterprise_Password_Policy.docx
│   ├── password_strength_distribution.png
│   ├── password_score_distribution.png
│   ├── password_length_vs_score.png
│   └── password_reuse_frequency.png
│
├── screenshots
│   ├── 01_Project_Overview.png
│   ├── 02_Library_Import.png
│   ├── 03_Dataset_Loading.png
│   ├── 04_Dataset_Information.png
│   ├── 05_Missing_Value_Check.png
│   ├── 06_Password_Scoring_Function.png
│   ├── 07_Strength_Classification.png
│   ├── 08_Strength_Summary.png
│   ├── 09_Reused_Passwords.png
│   ├── 10_Password_Reuse_Frequency.png
│   ├── 11_Bcrypt_Hashing.png
│   ├── 12_Plaintext_vs_Hashed.png
│   ├── 13_Strength_Distribution_Graph.png
│   ├── 14_Password_Length_vs_Score.png
│   ├── 15_Password_Reuse_Graph.png
│   ├── 16_Score_Distribution_Graph.png
│   └── 17_Final_Summary.png
│
├── requirements.txt
├── sample_output.csv
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🛠 Technologies Used

- Python 3
- Pandas
- Matplotlib
- Seaborn
- BCrypt
- Regular Expressions (Regex)
- Jupyter Notebook
- Visual Studio Code

---

# ⚙️ Features

- Password Strength Analysis
- Password Scoring System
- Weak/Moderate/Strong Classification
- Password Reuse Detection
- BCrypt Password Hashing
- Password Statistics
- CSV Export
- Graphical Visualizations
- Enterprise Password Policy Design

---

# 🔍 Password Strength Evaluation Criteria

Each password is evaluated based on the following criteria:

| Security Rule | Score |
|---------------|------:|
| Length ≥ 12 Characters | 1 |
| Uppercase Letter | 1 |
| Lowercase Letter | 1 |
| Numeric Character | 1 |
| Special Character | 1 |

### Classification

| Score | Strength |
|------:|----------|
| 0–2 | Weak |
| 3–4 | Moderate |
| 5 | Strong |

---

# 📊 Analysis Performed

The project performs the following security checks:

- Dataset Loading
- Dataset Validation
- Missing Value Detection
- Password Strength Scoring
- Password Classification
- Password Length Analysis
- Password Reuse Detection
- BCrypt Password Hashing
- Plaintext vs Hashed Password Comparison
- Graph Generation
- CSV Export

---

# 📈 Generated Visualizations

The project automatically generates the following graphs:

- Password Strength Distribution
- Password Score Distribution
- Password Length vs Strength Score
- Password Reuse Frequency

These graphs are stored inside the **reports/** folder.

---

# 🔐 BCrypt Password Hashing

Instead of storing plaintext passwords, BCrypt generates a unique salted hash for every password.

Example:

```
Original Password

Test@123

↓

BCrypt

↓

$2b$12$DE2ZIQPA...
```

This makes passwords resistant to:

- Rainbow Table Attacks
- Dictionary Attacks
- Brute Force Attacks

---

# ▶️ How to Run

### Clone Repository

```bash
git clone https://github.com/yourusername/Cognetix_Password_Security_Project.git
```

### Navigate to Project

```bash
cd Cognetix_Password_Security_Project
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Python Script

```bash
python scripts/password_analysis.py
```

or open

```
notebooks/password_analysis.ipynb
```

and execute all cells.

---

# 📂 Output

After execution, the project generates:

- sample_output.csv
- Password Strength Distribution Graph
- Password Score Distribution Graph
- Password Reuse Frequency Graph
- Password Length vs Score Graph

---

# 📑 Report

The project includes a professionally documented report:

**Enterprise Password Policy.docx**

The report covers:

- Introduction
- Objectives
- Methodology
- Password Strength Analysis
- Password Reuse Analysis
- BCrypt Hashing
- Data Analysis
- Graph Interpretation
- Enterprise Password Policy
- Recommendations
- Limitations
- Conclusion

---

# 📸 Project Screenshots

The **screenshots/** directory contains step-by-step execution screenshots, including:

- Library Import
- Dataset Loading
- Password Scoring
- Strength Classification
- BCrypt Hashing
- Password Reuse Detection
- Graph Generation
- Final Output

---

# 📈 Sample Results

| Metric | Value |
|---------|------:|
| Total Passwords | 56 |
| Weak Passwords | 15 |
| Moderate Passwords | 21 |
| Strong Passwords | 20 |
| Reused Passwords | 23 |

---

# 💡 Enterprise Security Recommendations

- Minimum password length of 12 characters
- Enforce uppercase, lowercase, numeric, and special characters
- Prevent password reuse
- Store passwords using BCrypt
- Implement Multi-Factor Authentication (MFA)
- Apply account lockout after repeated failures
- Perform regular password audits
- Conduct cybersecurity awareness training

---

# 🚀 Future Improvements

- Password Entropy Analysis
- Password Breach Detection
- Active Directory Integration
- Password Expiration Monitoring
- MFA Compliance Dashboard
- Interactive Web Dashboard
- Real-time Password Validation API

---

# 👨‍💻 Author

**Omkar Shinde**

Cyber Security Intern

Cognetix Technology

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Acknowledgements

- Cognetix Technology
- Python Community
- Pandas Documentation
- Matplotlib Documentation
- BCrypt Library
- Open Source Community

---

> **Developed as part of the Cognetix Technology Cyber Security Internship Program to demonstrate practical password security analysis, secure password storage, and enterprise password policy design.**
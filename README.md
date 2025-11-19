# 📊 Hypothesis Testing App

A simple and user-friendly Streamlit application for performing common hypothesis tests, including Z-tests and T-tests, with automatic calculation of test statistics, p-values, and visualizations.

This tool is designed to help students, data analysts, and anyone learning statistics run hypothesis tests without manually performing calculations.

## 🚀 Features

### ✅ Z-Test Module
* Use when the population standard deviation (σ) is known and sample size is at least 30.
* Supports:
   * One-tailed (left & right)
   * Two-tailed tests
* Computes:
   * Z-statistic
   * p-value
   * Critical values
   * Decision based on significance level α

### ✅ T-Test Module
* Use when σ is unknown and you rely on sample standard deviation or when sample size is less than 30.
* Supports:
   * One-tailed (left & right)
   * Two-tailed tests
* Computes:
   * t-statistic
   * p-value
   * Degrees of freedom
   * Critical values
   * Final decision

### 🎨 Additional UI Features
* Clean tabbed interface (Z-test / T-test).
* Sidebar with guidance for correct test usage.
* Built-in explanations of when each test should be used.

## 📥 Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/hypothesis-testing-app.git
cd hypothesis-testing-app
```

2. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run app.py
```

## 🧠 Usage

1. Navigate to the tab corresponding to your test of choice (Z-Test or T-Test).
2. Enter the required values:
   * Sample size
   * Means
   * Standard deviations
   * Significance level
   * Test type (one-tailed / two-tailed)
3. The app automatically computes:
   * Test statistic
   * p-value
   * Decision on H₀
   * Confidence intervals
4. A summary panel explains the statistical conclusions.

## ⚠️ Important Notes

Basic statistical knowledge is recommended to interpret results. This tool is for educational use only.

## 🔧 Future Improvements

These enhancements are planned for upcoming versions:

### ➕ Add Chi-Square Test Module
* Goodness-of-fit test
* Test of independence
* Chi-square critical values and decision logic

### ➕ Raw Data Input Feature
Allow users to upload or manually input raw data so the app can automatically:
* Compute sample mean
* Compute sample standard deviation
* Choose Z or T test automatically when possible
* Display full descriptive statistics

## 🤝 Contributing

Pull requests are welcome! If you have suggestions for new tests or UI improvements, feel free to open an issue.

## 📄 License

MIT License — free to use, modify, and distribute.
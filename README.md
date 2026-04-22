

## Project Overview
This project explores the **Tips dataset** (from Seaborn), which contains information about restaurant bills, tips, and customer demographics.  
The goal is to perform **Exploratory Data Analysis (EDA)** to uncover insights about tipping behavior.

##  Problem Statement
What factors influence the size of tips in restaurants?  
Can we identify patterns that explain tipping behavior by analyzing customer demographics and dining context?  
Finally, what are the key drivers of tip size?

## ⚙️ Approach
1. Load the Tips dataset (Seaborn).  
2. Perform basic exploration (shape, info, summary stats, missing values).  
3. Conduct univariate, bivariate, and multivariate analysis.  
4. # Steps in EDA
- **Basic Exploration**: Dataset shape, column info, summary statistics, missing values  
- **Univariate Analysis**: Distributions of tips and total bill, count of records by day  
- **Bivariate Analysis**: Relationship between bill and tip, tips by gender and day  
- **Multivariate Analysis**: Bill vs Tip colored by gender, Bill vs Tip colored by smoker status  
5.Create derived feature `tip_pct` (tip percentage relative to bill).  
6.Analyze relationships between tip size and:
   - Bill amount
   - Gender
   - Smoker status
   - Day of week
   - Meal time
   - Group size
7.Generate a correlation heatmap for numeric features.

# Key Insights
- Tips generally increase with bill size, but not proportionally.  
- Weekend days (Saturday/Sunday) show higher bills and tips.  
- Gender and smoker status show slight differences in tipping behavior.  
- Average tip percentage decreases as total bill increases.

##  Handling Errors
During correlation analysis, a `ValueError` occurred because categorical variables (e.g., 'Female', 'Dinner')
cannot be converted to floats.  

**Fix:** Select only numeric columns before computing correlations:
```python
numeric_cols = tips.select_dtypes(include=['float64', 'int64'])
sns.heatmap(numeric_cols.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap (Numeric Features)")
plt.show()

##  How to Run
1. Clone this repository.  
2. Install required libraries:
   ```bash
   pip install pandas seaborn matplotlib
   
  # RUN THE SCRIPT
   python tips_eda.py

## Key Drivers of Tip Size
- Total bill amount (strongest driver)  
- Group size  
- Day/time context (weekends, dinners)  
- Customer demographics (secondary drivers)  
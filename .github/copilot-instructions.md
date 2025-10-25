# AI Agent Instructions for Calories Burnt Prediction Project

## Project Overview
This is a Machine Learning project focused on predicting calories burned based on exercise and physical attributes data. The project uses Python and Jupyter notebooks for data analysis and model development, with Streamlit for the web interface.

## Key Dependencies
- Data Science: `numpy`, `pandas`, `matplotlib`, `seaborn`
- Machine Learning: `scikit-learn`, `xgboost`
- Web Interface: `streamlit`
- Model Persistence: `joblib`

## Key Components

### Data Files
- `calories.csv` / `calories (1).csv`: Contains calorie burning data
- `exercise.csv`: Contains exercise-related features and metrics

### Analysis Workflow
The main analysis is in `Calories_Burnt_Prediction_using_Machine_Learning.ipynb`, which contains the step-by-step ML pipeline including:
- Data preprocessing and exploration using pandas:
  - Data loading from CSV files
  - Feature distribution analysis
  - Correlation studies using seaborn
- Feature engineering and visualization:
  - Scatter plots for feature relationships
  - Feature importance analysis
  - Statistical summaries using `df.describe()`
- Model training and evaluation with multiple algorithms:
  - Linear Regression for baseline
  - Lasso and Ridge Regression for regularization
  - Random Forest for non-linear relationships
  - XGBoost for optimized performance
- Model persistence:
  - Export trained model using joblib (`calories_model.pkl`)
  - Integration with Streamlit web interface

### Python Environment
- Project uses a virtual environment (venv) for dependency management
- Key dependencies are managed through pip
- Activate the virtual environment before running any code:
  ```powershell
  .\Scripts\Activate.ps1  # For PowerShell
  ```

## Development Patterns

### Data Analysis Conventions
- Use Jupyter notebooks for exploratory data analysis and model development
- Keep data files in the root directory for easy access
- Maintain virtual environment isolation for reproducibility
- Suppress warnings using `warnings.filterwarnings('ignore')`
- Use seaborn for visualization with a consistent style
- Follow standard ML pipeline: load → preprocess → split → train → evaluate

### Model Development Workflow
1. Start with data exploration and preprocessing in the notebook
2. Perform feature engineering based on domain knowledge
3. Train and evaluate models using standard ML metrics
4. Export final model for deployment

## Integration Points
- Input: CSV files with exercise and calorie data
  - `calories.csv`: Target variable and basic metrics
  - `exercise.csv`: Detailed exercise features
- Model Interface:
  - Input features: Age, Height, Weight, Duration
  - Output: Predicted calories burned
- Web Application (`app.py`):
  - Streamlit-based user interface
  - Real-time prediction serving
  - User-friendly input forms with validation
  - Immediate feedback with prediction results

## Web Interface Implementation
The Streamlit app (`app.py`) provides:
- Clean, minimalist UI for predictions
- Input validation with min/max bounds
- Numeric input fields with sensible defaults
- One-click prediction functionality
- Clear display of results

## Getting Started
1. Clone the repository
2. Set up Python virtual environment:
   ```powershell
   python -m venv .
   .\Scripts\Activate.ps1
   pip install -r requirements.txt  # If available
   ```
3. Launch Jupyter notebook:
   ```powershell
   jupyter notebook "Calories_Burnt_Prediction_using_Machine_Learning.ipynb"
   ```

## Best Practices
- Run cells in sequential order in the notebook to maintain data state
- Document any data preprocessing steps clearly
- Version control the notebook and Python scripts, but not the virtual environment
- Use appropriate validation techniques for model evaluation
- Implement input validation in the web interface
- Keep the model pipeline consistent between training and serving
- Document model performance metrics and assumptions
- Use standard scaling for numeric features
- Handle outliers and missing data appropriately
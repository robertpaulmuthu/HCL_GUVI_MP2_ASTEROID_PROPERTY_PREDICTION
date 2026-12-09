
# ☄️ Planetary Defense Analytics
### Classifying and Predicting Asteroid Properties (V2)

<p align="center">
  <a href="https://hclguvimp2asteroidpropertyprediction-ngkr2kmnzsqhnk97asomvk.streamlit.app/">
    <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" alt="Streamlit App"/>
  </a>
</p>

<p align="center">
  <b>Explore. Predict. Protect Earth.</b>
</p>

---

## 🚀 Live Application

**Try the deployed application here:**

### 👉 [Planetary Defense Analytics – Live Streamlit App](https://hclguvimp2asteroidpropertyprediction-ngkr2kmnzsqhnk97asomvk.streamlit.app/)

**GitHub Repository:**  
[HCL GUVI MP2 – Asteroid Property Prediction](https://github.com/robertpaulmuthu/HCL_GUVI_MP2_ASTEROID_PROPERTY_PREDICTION)

---

## 📌 Project Overview

Planetary Defense Analytics is an end-to-end Machine Learning project developed to analyze asteroid properties and build predictive models using astronomical data.

Asteroids are celestial objects that orbit the Sun. Understanding their physical properties and orbital characteristics is important for studying Near-Earth Objects (NEOs).

This project focuses on two Machine Learning tasks:

1. **Asteroid Diameter Prediction – Regression**
   - Predicts the estimated diameter of an asteroid based on its physical and orbital parameters.

2. **Potentially Hazardous Asteroid (PHA) Classification – Classification**
   - Classifies an asteroid as Potentially Hazardous or Non-Potentially Hazardous based on selected asteroid parameters.

The trained Machine Learning models are integrated into an interactive Streamlit application and deployed online using Streamlit Community Cloud.

---

## 🎯 Project Objectives

- Analyze a large asteroid dataset.
- Understand asteroid physical properties and orbital characteristics.
- Perform data cleaning and preprocessing.
- Explore data distributions and identify skewness and outliers.
- Perform Exploratory Data Analysis (EDA).
- Identify relevant features for prediction.
- Avoid target leakage during feature selection.
- Build Regression and Classification models.
- Evaluate model performance using appropriate metrics.
- Save trained Machine Learning pipelines.
- Develop an interactive web application using Streamlit.
- Deploy the application online.

---

## 📊 Dataset Information

The project uses an asteroid dataset containing physical and orbital information.

**Original Dataset Shape:**

- Rows: 958,520
- Columns: 24

### Important Dataset Attributes

| Feature | Description |
|---|---|
| `neo` | Near-Earth Object indicator |
| `pha` | Potentially Hazardous Asteroid indicator |
| `H` | Absolute magnitude |
| `diameter` | Estimated asteroid diameter |
| `albedo` | Surface reflectivity |
| `e` | Orbital eccentricity |
| `a` | Semi-major axis |
| `q` | Perihelion distance |
| `i` | Orbital inclination |
| `om` | Longitude of ascending node |
| `w` | Argument of perihelion |
| `ma` | Mean anomaly |
| `ad` | Aphelion distance |
| `n` | Mean motion |
| `tp` | Time of perihelion passage |
| `per` | Orbital period |
| `moid` | Minimum orbit intersection distance |

The dataset also contains identifiers, uncertainty measurements and additional astronomical attributes.

---

## 🛠️ Project Workflow

The project was approached using a step-by-step Machine Learning lifecycle.

### Phase 1 – Understanding the Problem

The project was divided into two independent prediction problems.

**Case 1: PHA Classification**

- Problem Type: Binary Classification
- Target Variable: `pha`
- Objective: Predict whether an asteroid belongs to the PHA or Non-PHA category.

**Case 2: Diameter Prediction**

- Problem Type: Regression
- Target Variable: `diameter`
- Objective: Estimate asteroid diameter using relevant physical and orbital features.

### Phase 2 – Data Understanding and Cleaning

The original dataset was examined using:

- Dataset shape
- Data types
- Missing values
- Duplicate records
- Statistical descriptions
- Unique values
- Target distribution

Data cleaning activities included:

- Handling inconsistent data types.
- Removing unnecessary identifier columns.
- Removing uncertainty-related sigma columns.
- Identifying missing values.
- Preparing separate datasets for classification and regression.
- Removing records with missing target values.

The cleaned datasets were prepared independently for the two Machine Learning tasks.

### Phase 3 – Exploratory Data Analysis (EDA)

EDA was performed to understand the dataset before model development.

Activities included:

- Univariate analysis.
- Distribution analysis.
- Histograms.
- Box plots.
- Correlation analysis.
- Target class distribution.
- Skewness analysis.
- Outlier detection.

The analysis identified highly skewed numerical features, particularly orbital measurements such as semi-major axis, aphelion distance and orbital period.

Different transformation approaches were explored to understand how feature distributions could be improved.

### Phase 4 – Feature Selection and Data Preparation

Relevant features were selected separately for both prediction tasks.

**PHA Classification Features**

- `H`
- `e`
- `a`
- `i`
- `om`
- `w`
- `ma`
- `n`
- `tp`

The following columns were excluded to avoid target leakage or unnecessary information:

- `neo`
- `class`
- `moid`
- `moid_ld`

**Diameter Regression Features**

- `H`
- `albedo`
- `e`
- `a`
- `q`
- `i`
- `om`
- `w`
- `ma`
- `n`
- `tp`

The target variable was kept separate from the input features.

Training and testing datasets were prepared to evaluate model performance on unseen data.

### Phase 5 – Model Building

Two independent Machine Learning pipelines were developed.

**1. Diameter Prediction – Regression**

- Random Forest Regression was evaluated.
- Hyperparameter tuning was performed.
- The best model configuration was selected.
- The trained pipeline was saved for application use.

Best Random Forest Parameters:

| Parameter | Value |
|---|---:|
| `max_depth` | 20 |
| `n_estimators` | 200 |

**Regression Evaluation Results:**

| Metric | Result |
|---|---:|
| R² Score | 0.927669 |
| RMSE | 2.701254 |
| MAE | 0.424268 |

The model achieved an R² score of approximately 0.928 on the held-out test dataset.

**2. PHA Classification – Classification**

- A separate classification pipeline was developed.
- The PHA target distribution was examined.
- Relevant features were selected while avoiding target leakage.
- Classification model training and evaluation were performed.
- The trained best pipeline was saved for application use.

The PHA dataset contains a highly imbalanced target distribution:

| Class | Records |
|---|---:|
| Non-PHA (N) | 936,533 |
| PHA (Y) | 2,066 |

Because of this imbalance, classification performance should be interpreted using appropriate classification metrics rather than accuracy alone.

### Phase 6 – Model Saving and Reusability

The trained models were saved as reusable pipelines using Joblib.

Model files:

- `diameter_best_pipeline_compressed.pkl`
- `pha_best_pipeline.pkl`

The Diameter model was compressed to reduce its file size.

The saved pipelines are loaded by the Streamlit application, avoiding the need to retrain models whenever the application starts.

Lazy loading with Streamlit resource caching was implemented so that each model is loaded only when its corresponding prediction page requires it.

### Phase 7 – Streamlit Application Development

An interactive web application was developed using Streamlit.

The application contains three main sections:

**1. Home**
- Project introduction.
- Project overview.
- Technology information.
- Navigation to prediction pages.

**2. Diameter Prediction**
- Accepts asteroid physical and orbital parameters.
- Uses the trained Regression pipeline.
- Predicts the estimated asteroid diameter.
- Displays the prediction result.

**3. PHA Classification**
- Accepts the required asteroid parameters.
- Uses the trained Classification pipeline.
- Predicts the PHA category.
- Displays the classification result.

The application provides a simple interface for users to explore both Machine Learning models without directly running Python notebooks.

### Phase 8 – GitHub and Deployment

The project was prepared for deployment using Git and GitHub.

Activities included:

- Creating a GitHub repository.
- Tracking application source code.
- Managing dependencies using `requirements.txt`.
- Excluding unnecessary files using `.gitignore`.
- Managing large model files using Git LFS.
- Pushing project updates to the `main` branch.
- Connecting the GitHub repository to Streamlit Community Cloud.
- Deploying the application online.
- Testing all three application pages after deployment.

**Deployment Platform:** Streamlit Community Cloud

**Version Control:** Git and GitHub

**Large Model File Management:** Git LFS

---

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical operations |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Joblib | Model saving and loading |
| Streamlit | Web application development |
| VS Code | Development environment |
| Jupyter Notebook | Data analysis and model development |
| Git | Version control |
| GitHub | Source code repository |
| Git LFS | Large model file management |
| Streamlit Community Cloud | Application deployment |

---

## 📁 Important Project Files

| File | Purpose |
|---|---|
| `pda_app.py` | Main Streamlit application |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Files excluded from Git |
| `.gitattributes` | Git LFS configuration |
| `diameter_best_pipeline_compressed.pkl` | Trained Diameter Regression pipeline |
| `pha_best_pipeline.pkl` | Trained PHA Classification pipeline |

The original dataset is excluded from the Git repository.

---

## 💻 Run the Project Locally

### Step 1 – Clone the Repository

```bash
git clone https://github.com/robertpaulmuthu/HCL_GUVI_MP2_ASTEROID_PROPERTY_PREDICTION.git
```

### Step 2 – Navigate to the Project Folder

```bash
cd HCL_GUVI_MP2_ASTEROID_PROPERTY_PREDICTION
```

### Step 3 – Install Git LFS

Install Git LFS if it is not already available:

```bash
git lfs install
```

Download the large model files:

```bash
git lfs pull
```

### Step 4 – Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 5 – Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 6 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 7 – Run the Streamlit Application

```bash
streamlit run pda_app.py
```

The application will open in your browser.

---

## 📈 Key Project Outcomes

- Successfully analyzed a large asteroid dataset containing 958,520 records.
- Developed two separate Machine Learning prediction pipelines.
- Performed data cleaning, EDA and feature selection.
- Investigated skewness and outliers in numerical features.
- Avoided target leakage in the PHA classification workflow.
- Built and evaluated a Random Forest Regression model.
- Achieved an R² score of approximately 0.928 for Diameter Prediction.
- Saved trained models for reuse.
- Developed an interactive Streamlit application.
- Integrated both prediction models into a single application.
- Managed large model files using Git LFS.
- Successfully deployed the application using Streamlit Community Cloud.

---

## ⚠️ Important Note

This project is an educational Machine Learning application developed for asteroid property estimation and PHA classification using the available dataset and trained models.

The predictions are model-based estimates. They should not be treated as official astronomical measurements, real-time asteroid tracking information or an operational planetary defense warning system.

---

## 🔮 Future Enhancements

- Improve model performance through further experimentation.
- Explore additional asteroid features.
- Improve classification evaluation and handling of class imbalance.
- Add more interactive visualizations.
- Integrate updated astronomical datasets.
- Explore real-time asteroid information from reliable astronomical sources.

---

## 👨‍💻 Project Information

**Project Name:** Planetary Defense Analytics

**Project:** MP2 – Classifying and Predicting Asteroid Properties (V2)

**Learning Platform:** GUVI

**Development Environment:** Visual Studio Code

**Application Framework:** Streamlit

**Deployment:** Streamlit Community Cloud

---

## ⭐ Acknowledgement

This project was developed as part of the GUVI AI/ML learning journey, applying the concepts of data analysis, data preprocessing, exploratory data analysis, Machine Learning, model evaluation and application deployment.

---

### Explore. Predict. Protect Earth. ☄️

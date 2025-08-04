IMDB Dashboard (Data Analysis Project)
An interactive data analysis project that explores IMDb movie and TV series data using Python and Jupyter Notebook. This project includes comprehensive data cleaning, visualizations of genre trends, ratings, and content creators, and builds a simple content-based recommendation system.

📊 Project Highlights
📈 Exploratory Data Analysis (EDA) of IMDb data

🏆 Visualization of genres, ratings, release year trends, and top creators

🔍 Parental Guidance insights

🤖 Simple Recommendation System using TF-IDF & Cosine Similarity

🧹 Cleaned and structured datasets for movies & series

🗂️ Project Structure
bash
Copy
Edit
/
├── data.ipynb                  # Main Jupyter Notebook (analysis, visualizations, models)
├── data/                       # Cleaned datasets
│   ├── movie_after_cleaning.csv
│   ├── series_after_cleaning.csv
│   ├── splits_movie.xlsx
│   └── splits_series.xlsx
├── assets/                     # (Optional) Images, logos, custom CSS
├── requirements.txt            # Python dependencies
└── README.md                   # Project Documentation
🚀 Getting Started
Prerequisites
Python 3.8+

Jupyter Notebook or JupyterLab

Recommended: Use a virtual environment (venv or conda)

Installation
bash
Copy
Edit
git clone https://github.com/Hodanrz/IMDB_Dashboard.git
cd IMDB_Dashboard
python3 -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
pip install -r requirements.txt
Running the Notebook
bash
Copy
Edit
jupyter notebook data.ipynb
📊 Dataset Overview
The project uses pre-cleaned datasets located in the data/ directory:

movie_after_cleaning.csv: Cleaned movie metadata

series_after_cleaning.csv: Cleaned series metadata

splits_movie.xlsx and splits_series.xlsx: Categorized subsets for analysis

Attributes include:

Title, Description, Genre

IMDb Rating, Parental Guidance

Director, Writer, Stars

Release Year, etc.

🧠 Features Breakdown
1. Data Cleaning & Preprocessing
Handling missing data

Cleaning text columns (genre lists, descriptions)

Preparing dataframes for visual analysis

2. Visual Analytics
Genre distribution (pie charts, bar plots)

IMDb ratings spread

Yearly trends of content production

Top directors, writers, and stars visualized

3. Parental Guidance Insights
Distribution of content across parental guidance categories (G, PG, R, etc.)

4. Recommendation System
Content-Based Recommendation using TF-IDF vectors on textual metadata

Cosine Similarity to suggest similar titles based on input movie/series

🖼️ Example Visualizations
(Add screenshots of your notebook's plots and graphs here for visual appeal)

📦 Dependencies
Main Python packages used:

pandas
numpy
scikit-learn
matplotlib
seaborn
jupyter
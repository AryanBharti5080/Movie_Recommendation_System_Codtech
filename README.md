# Movie Recommendation System

A content-based movie recommendation system built with Streamlit. The app lets users select a movie and returns similar movie recommendations using precomputed similarity data.

## Features

- Interactive Streamlit web app
- Movie selection dropdown
- Top 5 similar movie recommendations
- Pretrained model files included in the `models` folder
- Notebook included for model building and experimentation

## Project Structure

```text
Movie Recommendation System/
├── app/
│   └── app.py
├── data/
│   ├── movies.csv
│   └── ratings.csv
├── models/
│   ├── movies.pkl
│   └── similarity.pkl
├── notebook/
│   └── movie_recommendation.ipynb
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/AryanBharti5080/Movie_Recommendation_System_Codtech.git
cd Movie_Recommendation_System_Codtech
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the App

From the project root, run:

```bash
streamlit run app/app.py
```

Then open the local Streamlit URL shown in the terminal.

## How It Works

The notebook creates movie features using genre information and calculates similarity scores with cosine similarity. The processed movie data and similarity matrix are saved as pickle files in the `models` directory. The Streamlit app loads these files and recommends the most similar movies for the selected title.

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- MovieLens dataset

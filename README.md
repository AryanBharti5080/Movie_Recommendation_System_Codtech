# Movie Recommendation System

## Overview

This project is a Content-Based Movie Recommendation System built using Python and Streamlit. The system recommends movies that are similar to a selected movie based on genre information.

The recommendation engine uses text vectorization and cosine similarity to identify movies with similar characteristics and provide personalized suggestions.

## Features

* Select a movie from the dropdown menu
* Get 5 similar movie recommendations instantly
* Interactive web interface using Streamlit
* Content-based filtering approach
* Fast and lightweight recommendation engine

## Dataset

The project uses the MovieLens Small Dataset.

Dataset files used:

* movies.csv
* ratings.csv (optional, included in dataset)

Main columns used:

* Movie Title
* Genres

Dataset Size:

* 9,742 Movies
* Multiple genre categories

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

## Project Workflow

### 1. Data Collection

Loaded movie information from the MovieLens dataset.

### 2. Data Preprocessing

* Selected movie titles and genres
* Created a tags feature using genre information
* Converted genre text into a suitable format for vectorization

### 3. Feature Engineering

Used CountVectorizer to transform movie genres into numerical vectors.

### 4. Similarity Calculation

Applied Cosine Similarity to measure similarity between movies.

### 5. Recommendation Generation

Created a recommendation function that returns the top 5 most similar movies based on genre similarity.

### 6. Streamlit Application

Developed an interactive user interface where users can:

* Select a movie
* Generate recommendations
* View similar movies instantly

## Project Structure

Movie-Recommendation-System/

├── data/

│   ├── movies.csv

│   └── ratings.csv

├── models/

│   ├── movies.pkl

│   └── similarity.pkl

├── notebooks/

│   └── movie_recommendation.ipynb

├── app/

│   └── app.py

├── requirements.txt

└── README.md

## Installation

### Clone Repository

```bash
git clone <repository-link>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
streamlit run app/app.py
```

## Example

### Input

```text
Toy Story (1995)
```

### Recommended Movies

```text
Antz (1998)
Toy Story 2 (1999)
Adventures of Rocky and Bullwinkle, The (2000)
Emperor's New Groove, The (2000)
Monsters, Inc. (2001)
```

## Learning Outcomes

Through this project, the following concepts were explored:

* Recommendation Systems
* Content-Based Filtering
* Feature Engineering
* Text Vectorization
* Cosine Similarity
* Streamlit Application Development

## Conclusion

This project demonstrates how content-based recommendation systems can suggest similar movies using genre information. By combining text vectorization and cosine similarity, the system provides relevant movie recommendations through a simple and interactive Streamlit application.

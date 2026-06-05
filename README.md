# Movie Recommendation System

A content-based movie recommendation system built with Python and Streamlit. This project recommends movies similar to the title selected by the user. It uses preprocessed MovieLens data and a saved cosine similarity matrix to generate fast recommendations inside a simple web interface.

## Repository

GitHub Repository:

```text
https://github.com/AryanBharti5080/Movie_Recommendation_System_Codtech.git
```

## Project Overview

The goal of this project is to provide movie recommendations based on movie similarity. Instead of using user ratings or collaborative filtering, this system uses content-based filtering. Movies are compared using their available feature information, and the most similar movies are returned as recommendations.

The Streamlit application loads two saved model files:

- `movies.pkl`: processed movie information used by the app
- `similarity.pkl`: precomputed similarity matrix used to find related movies

When a user selects a movie from the dropdown and clicks the recommendation button, the app finds the selected movie in the dataset, compares it with the similarity matrix, and displays the top 5 similar movie titles.

## Features

- Simple and interactive Streamlit web interface
- Dropdown list for selecting a movie
- Top 5 movie recommendations
- Precomputed similarity matrix for quick results
- Jupyter notebook included for model development
- MovieLens dataset files included
- Git LFS support for large model files

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Pickle
- MovieLens dataset
- Git LFS

## Project Structure

```text
Movie Recommendation System/
|-- app/
|   |-- app.py
|-- data/
|   |-- movies.csv
|   |-- ratings.csv
|-- models/
|   |-- movies.pkl
|   |-- similarity.pkl
|-- notebook/
|   |-- movie_recommendation.ipynb
|-- .gitattributes
|-- README.md
|-- requirements.txt
```

## File Description

### `app/app.py`

This is the main Streamlit application file. It loads the saved pickle files from the `models` folder and displays the user interface for selecting movies and viewing recommendations.

### `data/movies.csv`

Contains movie metadata from the MovieLens dataset, including movie titles and genre information.

### `data/ratings.csv`

Contains user rating data from the MovieLens dataset. This file is mainly used during analysis and experimentation in the notebook.

### `models/movies.pkl`

Contains the processed movie dataframe used by the Streamlit app.

### `models/similarity.pkl`

Contains the precomputed cosine similarity matrix. This file is large, so it is tracked using Git LFS.

### `notebook/movie_recommendation.ipynb`

Jupyter notebook used for data loading, preprocessing, feature extraction, similarity calculation, and model export.

### `requirements.txt`

Contains the Python packages required to run the project.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/AryanBharti5080/Movie_Recommendation_System_Codtech.git
cd Movie_Recommendation_System_Codtech
```

### 2. Install Git LFS

This project uses Git LFS because the saved model files are large. If Git LFS is not installed, install it first:

```bash
git lfs install
```

After cloning, make sure the LFS files are downloaded:

```bash
git lfs pull
```

### 3. Create a Virtual Environment

Creating a virtual environment is recommended.

For Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

For macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Run the Streamlit app from the project root:

```bash
streamlit run app/app.py
```

After running the command, Streamlit will display a local URL in the terminal. Open that URL in your browser to use the movie recommendation system.

Common local URL:

```text
http://localhost:8501
```

## How the Recommendation System Works

1. The movie dataset is loaded and cleaned in the notebook.
2. Movie features are created using available content information such as genres.
3. Text-based features are converted into numerical vectors using Scikit-learn.
4. Cosine similarity is calculated between movies.
5. The processed movie dataframe and similarity matrix are saved as pickle files.
6. The Streamlit app loads the saved files.
7. When the user selects a movie, the app finds the most similar movie titles and displays the top recommendations.

## Recommendation Logic

The app uses the selected movie title to find its index in the processed movie dataframe. It then reads the similarity scores for that movie and sorts them in descending order. The first result is skipped because it is the selected movie itself. The next 5 movies are returned as recommendations.

## Example Usage

1. Start the Streamlit app.
2. Select a movie from the dropdown menu.
3. Click `Recommend Movies`.
4. View the recommended movie titles displayed on the page.

## Dependencies

The main dependencies are:

```text
streamlit
pandas
scikit-learn
numpy
```

Install them with:

```bash
pip install -r requirements.txt
```

## Dataset

This project uses MovieLens-style movie and rating data. The dataset files are available in the `data` directory:

- `movies.csv`
- `ratings.csv`

The recommendation app mainly depends on the processed files in the `models` directory.

## Git LFS Note

The file `models/similarity.pkl` is very large, so it is stored using Git LFS. If the model files do not download correctly after cloning the repository, run:

```bash
git lfs pull
```

If Git LFS is not installed, download and install it from:

```text
https://git-lfs.com/
```

## Future Improvements

- Add movie posters using an external movie API
- Add search functionality for faster movie selection
- Improve the UI design with more movie details
- Add collaborative filtering using user ratings
- Add hybrid recommendations using both content and rating data
- Deploy the app on Streamlit Community Cloud or another hosting platform

## Author

Aryan Bharti

## License

This project is created for learning and academic purposes.

import streamlit as st
import pickle
import pandas as pd

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬"
)

movies = pickle.load(
    open("models/movies.pkl", "rb")
)

similarity = pickle.load(
    open("models/similarity.pkl", "rb")
)

def recommend(movie):

    movie_index = movies[
        movies["title"] == movie
    ].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in movie_list:
        recommendations.append(
            movies.iloc[i[0]].title
        )

    return recommendations

st.title("🎬 Movie Recommendation System")
st.write(
    "Select a movie and get similar movie recommendations."
)

selected_movie = st.selectbox(
    "Choose a Movie",
    movies["title"].values
)

if st.button("Recommend Movies"):
    recommendations = recommend(
     selected_movie
    )

    for movie in recommendations:
      st.success(movie)
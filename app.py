import os
import pickle
import gdown
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Movie Recommendation System", layout="centered")

SIMILARITY_FILE = "similarity.pkl"
FILE_ID = "1VxeY06T8OMgxgROjGo8muf-fxuczvc7j"


@st.cache_resource
def load_data():
    movies = pickle.load(open("movies.pkl", "rb"))
    if not isinstance(movies, pd.DataFrame):
        movies = pd.DataFrame(movies)

    if not os.path.exists(SIMILARITY_FILE):
        with st.spinner("Downloading similarity model (only once)..."):
            url = f"https://drive.google.com/uc?id={FILE_ID}"
            gdown.download(url, SIMILARITY_FILE, quiet=False)

    similarity = pickle.load(open(SIMILARITY_FILE, "rb"))
    return movies, similarity


def recommend(movie, movies, similarity):
    index = movies[movies["title"] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1]
    )
    recommended_movies = []
    for i in distances[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies


st.title("Movie Recommendation System")
st.write("Select a movie you like, and get 5 similar movie recommendations!")

movies, similarity = load_data()

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movies["title"].values,
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie, movies, similarity)
    st.subheader("Recommended Movies:")
    for idx, title in enumerate(recommendations, start=1):
        st.write(f"{idx}. **{title}**")

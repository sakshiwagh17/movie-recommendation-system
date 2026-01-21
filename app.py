import streamlit as st
import pickle
import pandas as pd

movies_dict=pickle.load(open("movies_dict.pkl","rb"))
movies=pd.DataFrame(movies_dict)

st.title("Movie Recommender system")


selected_movie_name = st.selectbox(
    "How would you like to be contacted?",
    movies['title'].values,
)

if st.button("Recommend",type="primary"):
    st.write(selected_movie_name)
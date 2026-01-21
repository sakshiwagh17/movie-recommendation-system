# 🎬 Movie Recommendation System

A **Content-Based Movie Recommendation System** that suggests similar movies based on textual features such as genres, keywords, cast, crew, and overview. The project includes a **Streamlit-based interactive frontend** for easy user interaction.

---

## 📌 Features

- Recommends movies similar to a selected movie
- Uses **content-based filtering** (no user history required)
- Text vectorization using **CountVectorizer / TF-IDF**
- Cosine similarity for recommendation scoring
- Interactive **Streamlit web interface**
- Fast and lightweight – works on local machine

---

## 🧠 How It Works (Architecture)

**Input → Processing → Output**

1. **Input**: User selects a movie from dropdown (Streamlit UI)
2. **Processing**:
   - Text preprocessing (merge genres, keywords, cast, crew, overview)
   - Vectorization of text data
   - Cosine similarity computation
3. **Output**: Top N recommended movies displayed on UI

---

## 📂 Dataset Used

- **TMDB Movie Dataset**
- Contains:
  - Movie title
  - Genres
  - Keywords
  - Cast
  - Crew (Director)
  - Overview

> Dataset is preprocessed to remove null values and unnecessary columns.

---

## 🔧 Technologies & Tools Used

### Backend / ML
- Python
- Pandas, NumPy
- Scikit-learn
- NLTK (optional preprocessing)

### Frontend
- **Streamlit** (UI development)

### Others
- Jupyter Notebook
- Pickle (model & similarity matrix storage)

---

## 🧪 Algorithm Used

- **Content-Based Filtering**
- **CountVectorizer / TF-IDF Vectorizer**
- **Cosine Similarity**

---

## 🖥️ Frontend (Streamlit)

- Dropdown to select movie
- Button to generate recommendations
- Clean and simple UI
- Real-time results

---

## ▶️ How to Run the Project

```bash
# Install dependencies
pip install pandas numpy scikit-learn streamlit

# Run Streamlit app
streamlit run app.py

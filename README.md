# 🎬 Movie Recommendation System

A **Content-Based Movie Recommendation System** built using Python, Scikit-learn, and Cosine Similarity on the TMDB 5000 dataset. Select a movie you like, and the app recommends 5 similar movies.

## Live Demo
** [Click here to open the live app](https://movie-recommendation-system-al5w.onrender.com)**

> *Note: Since the app is hosted on Render's free tier, it may take 50–60 seconds to wake up if it has been inactive for a while.*

## How It Works
1. **Data Preprocessing:** Combined and cleaned the TMDB 5000 movies and credits datasets in the Jupyter Notebook (`movie recommendation system.ipynb`).
2. **Recommendation Logic:** Used **Cosine Similarity** (via Scikit-learn) to measure similarity between movies and generate the top 5 recommendations.
3. **Web App & Deployment:** Built the interactive UI with **Streamlit** and deployed it on **Render**.
4. **Model Handling:** Because the `similarity.pkl` matrix is too large for GitHub, it is hosted on Google Drive and downloaded automatically once when the app starts using `gdown`.

## Tech Stack
- **Language:** Python
- **Web Framework:** Streamlit
- **Data & ML:** Pandas, NumPy, Scikit-learn (Cosine Similarity)
- **Cloud Asset Loading:** `gdown` (Google Drive)
- **Deployment:** Render

## Repository Structure
- `app.py` – Main Streamlit application script
- `movie recommendation system.ipynb` – Jupyter Notebook for data preprocessing and model building
- `movies.pkl` / `movies_dict.pkl` – Processed movie metadata
- `requirements.txt` – Python dependencies required to run the app
- `tmdb_5000_movies.csv` – Raw TMDB movies dataset (backup)
- `tmdb_5000_credits.zip` – Raw TMDB credits dataset (compressed backup)

## Run Locally
1. Clone the repository:
   git clone https://github.com/unmuktraaj/movie-recommendation-system.git
   cd movie-recommendation-system

2. Install the dependencies:
   pip install -r requirements.txt

3. Run the Streamlit app:
   streamlit run app.py
   *(The app will automatically download `similarity.pkl` from Google Drive on the first run.)*

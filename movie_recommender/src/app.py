import streamlit as st
import os
from engine import MovieRecommenderEngine

st.set_page_config(page_title="StreamFlix Hub", page_icon="🎬", layout="wide")

# Netflix Global Canvas Style Specifications
st.markdown("""
    <style>
        .stApp { background-color: #111111; color: #FFFFFF; }
        h1, h2, h3 { color: #E50914 !important; font-family: 'Arial Black', sans-serif; }
        
        /* Navigation Matrix Bar styles */
        .nav-bar { display: flex; justify-content: flex-start; gap: 10px; margin-bottom: 25px; }
        
        /* Movie grid card architecture */
        .movie-card {
            background-color: #181818; border-radius: 6px; padding: 0px; margin-bottom: 20px;
            transition: transform 0.3s ease, border-color 0.3s ease; border: 1px solid #222; height: 100%;
        }
        .movie-card:hover { transform: scale(1.05); border-color: #E50914; box-shadow: 0px 4px 20px rgba(229,9,20,0.2); }
        .movie-img { width: 100%; height: 200px; object-fit: cover; border-top-left-radius: 6px; border-top-right-radius: 6px; background-color: #222; }
        .movie-info { padding: 14px; }
        .movie-title { font-size: 16px; font-weight: bold; color: #FFF; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; margin-bottom: 4px; }
        .movie-meta { font-size: 12px; color: #E50914; font-weight: 600; margin-bottom: 4px; }
        .movie-country { font-size: 11px; color: #888888; margin-bottom: 8px; }
        .movie-desc { font-size: 12px; color: #CCCCCC; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; line-height: 1.4; }
        
        /* Banner spotlight styling */
        .hero-banner { background: linear-gradient(180deg, rgba(20,20,20,0) 0%, rgba(17,17,17,1) 100%), #1c1c1c; padding: 40px; border-radius: 8px; border-left: 5px solid #E50914; margin-bottom: 25px; }
    </style>
""", unsafe_allow_html=True)

DATA_FILE = os.path.join(os.path.dirname(__file__), '../data/movies.csv')
@st.cache_resource
def load_engine(): return MovieRecommenderEngine(DATA_FILE)
engine = load_engine()

def get_dynamic_thumbnail():
    """Returns a premium dark cinema hall image background for every movie card asset."""
    return "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=500&q=80"

if 'page_route' not in st.session_state:
    st.session_state.page_route = 'Home'

# --- MAIN CONTROLLER NAVIGATION PANEL ---
st.write("")
nav_cols = st.columns([1, 1.2, 1.2, 1, 4])
with nav_cols[0]:
    if st.button("🏠 Home", use_container_width=True): st.session_state.page_route = 'Home'
with nav_cols[1]:
    if st.button("🔍 AI Recommender", use_container_width=True): st.session_state.page_route = 'Search'
with nav_cols[2]:
    if st.button("📂 All Genres", use_container_width=True): st.session_state.page_route = 'Genres'
with nav_cols[3]:
    if st.button("🎭 Dramas", use_container_width=True): st.session_state.page_route = 'Dramas'

st.write("---")

def display_movie_gallery(df_source, target_cols=4):
    if df_source.empty:
        st.info("No active titles located.")
        return
    columns = st.columns(target_cols)
    for idx, row in df_source.reset_index().iterrows():
        with columns[idx % target_cols]:
            img_url = get_dynamic_thumbnail()
            st.markdown(f"""
                <div class="movie-card">
                    <img class="movie-img" src="{img_url}">
                    <div class="movie-info">
                        <div class="movie-title">{row['title']}</div>
                        <div class="movie-meta">{row['release_year']} • {row['genres']}</div>
                        <div class="movie-country">🌍 {row['country']}</div>
                        <div class="movie-desc">{row['overview']}</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

# --- VIEW INTERFACES ---

if st.session_state.page_route == 'Home':
    st.markdown("""
        <div class="hero-banner">
            <h1 style='margin:0; font-size:38px;'>STREAMFLIX UNLIMITED</h1>
            <p style='color:#AAA; font-size:16px; margin-top:5px;'>Explore thousands of global titles across Marvel, DC, and international productions updated through 2025.</p>
        </div>
    """, unsafe_allow_html=True)
    st.subheader("Trending Now (Latest 2024 - 2025 Releases)")
    display_movie_gallery(engine.get_latest_movies(12))

elif st.session_state.page_route == 'Search':
    st.subheader("AI Content Discovery Engine")
    search_box = st.selectbox(
        "Type or select a base anchor title to generate targeted recommendations:",
        options=engine.get_all_titles(),
        index=0
    )
    if search_box:
        anchor, recs = engine.recommend_hybrid(search_box, num_recommendations=8)
        
        st.write(""); st.write("")
        st.subheader("🎯 Selected Target Entry")
        display_movie_gallery(anchor, target_cols=1)
        
        st.write("---")
        st.subheader("🔥 More Like This (Franchise & Studio Smart Match Rows)")
        display_movie_gallery(recs, target_cols=4)

elif st.session_state.page_route == 'Genres':
    st.subheader("Browse Content Categories")
    chosen_genre = st.selectbox("Choose a genre profile:", options=engine.get_unique_genres())
    if chosen_genre:
        st.write(""); st.write("")
        st.subheader(f"Top Featured {chosen_genre} Releases:")
        display_movie_gallery(engine.filter_by_genre(chosen_genre).head(12))

elif st.session_state.page_route == 'Dramas':
    st.subheader("The Drama Collection")
    display_movie_gallery(engine.filter_by_genre("Dramas").head(12))
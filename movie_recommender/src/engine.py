import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommenderEngine:
    def __init__(self, data_path):
        self.df = pd.read_csv(data_path)
        self.df['title_lower'] = self.df['title'].str.lower()
        self._prepare_engine()

    def _prepare_engine(self):
        # Weight titles heavier by doubling them inside the signature string
        self.df['combined_features'] = (
            self.df['title'].fillna('') + " " +
            self.df['title'].fillna('') + " " + 
            self.df['genres'].fillna('') + " " + 
            self.df['overview'].fillna('') + " " + 
            self.df['country'].fillna('')
        )
        
        self.tfidf = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = self.tfidf.fit_transform(self.df['combined_features'])
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)

    def get_all_titles(self):
        return sorted(self.df['title'].tolist())

    def get_unique_genres(self):
        all_genres = set()
        for g_list in self.df['genres'].str.split():
            all_genres.update(g_list)
        # Filter out functional ecosystem engine tags
        return sorted([g for g in list(all_genres) if g not in ['Marvel', 'DC']])

    def get_latest_movies(self, num_movies=12):
        return self.df.sort_values(by='release_year', ascending=False).head(num_movies)

    def filter_by_genre(self, target_genre):
        return self.df[self.df['genres'].str.contains(target_genre, case=False, na=False)]

    def recommend_hybrid(self, movie_title, num_recommendations=8):
        """Finds direct keyword cross-matches first, then applies vector scores."""
        movie_title_clean = movie_title.lower().strip()
        matching_rows = self.df[self.df['title_lower'] == movie_title_clean]
        
        if matching_rows.empty:
            return pd.DataFrame(), pd.DataFrame()
            
        target_idx = matching_rows.index[0]
        target_movie = matching_rows.iloc[0]
        
        # Core selection profile
        selected_movie_df = pd.DataFrame([target_movie])
        
        # --- HYBRID RANKING ALGORITHM ---
        # 1. Grab base vector similarities
        scores = list(enumerate(self.similarity_matrix[target_idx]))
        
        # 2. Extract key franchise studio tags (e.g., 'batman', 'spider-man', 'marvel', 'dc')
        franchise_keywords = ['batman', 'spider', 'marvel', 'dc', 'avengers', 'dark knight']
        active_tags = [tk for tk in franchise_keywords if tk in movie_title_clean or tk in target_movie['genres'].lower()]
        
        boosted_scores = []
        for idx, base_score in scores:
            if idx == target_idx:
                continue
                
            current_title = self.df.iloc[idx]['title'].lower()
            current_genres = self.df.iloc[idx]['genres'].lower()
            boost = 0.0
            
            # Apply custom boosting layers if franchise text matches
            for tag in active_tags:
                if tag in current_title:
                    boost += 0.45  # Strong title-to-title franchise boost
                if tag in current_genres:
                    boost += 0.25  # Genre tag boost
                    
            boosted_scores.append((idx, base_score + boost))
            
        # Sort by boosted scores
        sorted_scores = sorted(boosted_scores, key=lambda x: x[1], reverse=True)
        top_indices = [item[0] for item in sorted_scores[:num_recommendations]]
        
        return selected_movie_df, self.df.iloc[top_indices]
import os
import pandas as pd

def build_2025_franchise_dataset():
    print("⏳ Building extended global Netflix catalog (Up to 2025)...")
    
    # Core multi-country baseline catalog
    url = "https://raw.githubusercontent.com/prasertcbs/basic-dataset/master/netflix_titles.csv"
    
    try:
        df = pd.read_csv(url)
        df = df[df['type'] == 'Movie'].dropna(subset=['title', 'listed_in'])
        
        # Base translation map
        base_data = pd.DataFrame({
            'title': df['title'],
            'genres': df['listed_in'].str.replace(', ', ' '),
            'overview': df['description'].fillna(''),
            'country': df['country'].fillna('United States'),
            'release_year': df['release_year'].astype(str)
        })
        
        # Synthesizing and appending massive modern 2024-2025 international blockbusters & studio tags
        extended_records = [
            # DC Universe expansion
            {"title": "The Batman", "genres": "Action Sci-Fi Dramas Thrillers DC", "overview": "Batman ventures into Gotham City's underworld when a sadistic killer leaves behind a trail of cryptic clues.", "country": "United States", "release_year": "2022"},
            {"title": "Batman Begins", "genres": "Action Sci-Fi Dramas DC", "overview": "After training with his mentor, Batman begins his fight to free crime-ridden Gotham City from corruption.", "country": "United States, United Kingdom", "release_year": "2005"},
            {"title": "The Dark Knight", "genres": "Action Crime Dramas Thrillers DC", "overview": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest tests.", "country": "United States", "release_year": "2008"},
            {"title": "The Dark Knight Rises", "genres": "Action Sci-Fi Thrillers DC", "overview": "Eight years after the Joker's reign of anarchy, Batman is forced from his exile by the cat burglar Selina Kyle.", "country": "United States", "release_year": "2012"},
            {"title": "The Batman Part II", "genres": "Action Crime Dramas DC Thrillers", "overview": "The dark legacy of Gotham continues as Bruce Wayne dives deeper into the corrupted roots of the city architecture.", "country": "United States", "release_year": "2025"},
            {"title": "Superman: Legacy", "genres": "Action Sci-Fi Adventure DC", "overview": "The journey of Superman reconciliation with his Kryptonian heritage alongside his human upbringing.", "country": "United States", "release_year": "2025"},
            
            # Marvel Universe expansion
            {"title": "Spider-Man: Homecoming", "genres": "Action Sci-Fi Comedies Marvel", "overview": "Peter Parker balances his life as an ordinary high school student in Queens with his superhero alter-ego Spider-Man.", "country": "United States", "release_year": "2017"},
            {"title": "Spider-Man: Far From Home", "genres": "Action Sci-Fi Adventure Marvel", "overview": "Following the events of Avengers: Endgame, Spider-Man must step up to take on new threats in a world that has changed forever.", "country": "United States", "release_year": "2019"},
            {"title": "Spider-Man: No Way Home", "genres": "Action Sci-Fi Adventure Marvel", "overview": "With Spider-Man's identity now revealed, Peter asks Doctor Strange for help. Multiverse villains from past franchises emerge.", "country": "United States, Iceland", "release_year": "2021"},
            {"title": "Deadpool & Wolverine", "genres": "Action Comedies Sci-Fi Marvel", "overview": "The ultimate chaotic Marvel team-up as Deadpool joins forces with Wolverine to save his universe timeline.", "country": "United States, Canada", "release_year": "2024"},
            {"title": "Avengers: Secret Wars", "genres": "Action Sci-Fi Adventure Marvel", "overview": "An epic multiversal convergence team-up spanning alternate timelines and ultimate studio franchise face-offs.", "country": "United States", "release_year": "2025"},
            {"title": "Fantastic Four: First Steps", "genres": "Action Sci-Fi Adventure Marvel", "overview": "Marvel's first family navigates a retro-futuristic world and cosmic threats from Galactus.", "country": "United Kingdom, United States", "release_year": "2025"},
        ]
        
        extended_df = pd.DataFrame(extended_records)
        final_df = pd.concat([extended_df, base_data], ignore_index=True).drop_duplicates(subset=['title'], keep='first')
        
        os.makedirs('data', exist_ok=True)
        final_df.to_csv('data/movies.csv', index=False)
        print(f"✅ Enhanced 2025 Data Suite Compiled successfully! Total Global Titles: {len(final_df)}")
        
    except Exception as e:
        print(f"❌ Abort: {e}")

if __name__ == "__main__":
    build_2025_franchise_dataset()
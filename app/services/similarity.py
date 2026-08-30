import logging
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
from sqlalchemy import create_engine
from app.models.database import DATABASE_URL

logger = logging.getLogger(__name__)


class SimilarityEngine:
    """Service handling in-memory caching and player similarity searches."""

    METRIC_COLUMNS = [
        "goals_per90",
        "assists_per90",
        "xg_per90",
        "xa_per90",
        "shots_per90",
        "shots_on_target_per90",
        "passes_completed_per90",
        "passes_attempted_per90",
        "pass_completion_pct",
        "progressive_passes_per90",
        "key_passes_per90",
        "passes_into_final_third_per90",
        "passes_into_penalty_area_per90",
    ]

    def __init__(self):
        self.df: pd.DataFrame = pd.DataFrame()
        self.scaled_matrix = None
        self.scaler = StandardScaler()

    def load_data(self):
        """Query PostgreSQL database into pandas DataFrame and pre-compute scaled matrix."""
        logger.info("Loading player statistical dataset into memory...")
        engine = create_engine(DATABASE_URL)
        try:
            query = "SELECT * FROM players"
            self.df = pd.read_sql(query, con=engine)
            logger.info(f"Loaded {len(self.df)} players into memory cache.")

            if not self.df.empty:
                # Fill missing metric columns with 0.0
                for col in self.METRIC_COLUMNS:
                    if col not in self.df.columns:
                        self.df[col] = 0.0
                    else:
                        self.df[col] = self.df[col].fillna(0.0)

                # Fit scaler and normalize metrics for accurate cosine similarity
                metrics_data = self.df[self.METRIC_COLUMNS]
                self.scaled_matrix = self.scaler.fit_transform(metrics_data)
                logger.info("Player metrics matrix successfully scaled and cached.")
            else:
                logger.warning("Database returned an empty player dataset.")

        except Exception as e:
            logger.error(f"Error loading player dataset from database: {str(e)}")
            self.df = pd.DataFrame()
            self.scaled_matrix = None

    def find_similar_players(self, player_name: str, top_n: int = 5):
        """
        Search for players with statistical profiles most similar to the target player.

        Args:
            player_name: Target player name.
            top_n: Number of similar players to return.

        Returns:
            List of dictionaries containing target info and list of top N matches with similarity score.
        """
        if self.df.empty or self.scaled_matrix is None:
            # Try reloading if data wasn't initialized
            self.load_data()
            if self.df.empty or self.scaled_matrix is None:
                raise ValueError("Player database is empty or not loaded.")

        # Perform case-insensitive search for target player
        player_mask = self.df["player_name"].str.contains(player_name, case=False, na=False)
        matched_indices = self.df[player_mask].index.tolist()

        if not matched_indices:
            raise KeyError(f"Player '{player_name}' not found in the database.")

        # Take the first matched index as target
        target_idx = matched_indices[0]
        target_player_info = self.df.iloc[target_idx].to_dict()

        # Compute cosine similarity between target player and all players
        target_vector = self.scaled_matrix[target_idx].reshape(1, -1)
        similarity_scores = cosine_similarity(target_vector, self.scaled_matrix).flatten()

        # Sort indices by similarity score descending
        sorted_indices = similarity_scores.argsort()[::-1]

        similar_players = []
        for idx in sorted_indices:
            # Exclude the target player itself from recommendations
            if idx == target_idx:
                continue

            row = self.df.iloc[idx]
            sim_pct = round(float(similarity_scores[idx]) * 100, 2)

            similar_players.append({
                "player_name": row["player_name"],
                "league": row["league"],
                "season": row["season"],
                "team": row["team"],
                "position": row["position"],
                "similarity_percentage": sim_pct,
                "metrics": {col: float(row[col]) for col in self.METRIC_COLUMNS if col in row}
            })

            if len(similar_players) >= top_n:
                break

        return {
            "target_player": {
                "player_name": target_player_info["player_name"],
                "league": target_player_info["league"],
                "season": target_player_info["season"],
                "team": target_player_info.get("team", "Unknown"),
                "position": target_player_info.get("position", "Unknown"),
            },
            "similar_players": similar_players
        }

    def search_players(self, query: str, limit: int = 10):
        """
        Search for player names matching the query string (case-insensitive substring).

        Args:
            query: Substring to search for.
            limit: Maximum number of suggestions to return.

        Returns:
            List of dictionaries with player_name, team, position, and league.
        """
        if self.df.empty:
            self.load_data()
            if self.df.empty:
                return []

        if not query or not query.strip():
            return []

        clean_query = query.strip()
        clean_query_tokens = clean_query.lower().split()
        
        def match_tokens(name):
            if not isinstance(name, str):
                return False
            name_lower = name.lower()
            return all(token in name_lower for token in clean_query_tokens)

        mask = self.df["player_name"].apply(match_tokens)
        matches = self.df[mask].head(limit)

        results = []
        for _, row in matches.iterrows():
            results.append({
                "player_name": row["player_name"],
                "team": row.get("team", "Unknown"),
                "position": row.get("position", "Unknown"),
                "league": row.get("league", "Unknown")
            })

        return results


# Global singleton instance for in-memory caching
similarity_engine = SimilarityEngine()

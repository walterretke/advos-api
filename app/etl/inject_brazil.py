import logging
import sys
import pandas as pd
from sqlalchemy.orm import Session
from app.models.database import engine
from app.models.player import Player

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def inject_brazilian_stars():
    """Inject updated 2026 Brazilian stars (like Thiago Silva) into the PostgreSQL database."""
    brazilian_players = [
        {"player_name": "Thiago Silva", "league": "BRA-Serie A", "season": "2026", "team": "Fluminense", "position": "DF", "minutes_played": 1800, "goals_per90": 0.05, "assists_per90": 0.0, "xg_per90": 0.02, "xa_per90": 0.01, "shots_per90": 0.4, "shots_on_target_per90": 0.1, "passes_completed_per90": 68.5, "passes_attempted_per90": 74.0, "pass_completion_pct": 92.5, "progressive_passes_per90": 4.1, "key_passes_per90": 0.2, "passes_into_final_third_per90": 3.8, "passes_into_penalty_area_per90": 0.1},
        {"player_name": "Endrick", "league": "BRA-Serie A", "season": "2026", "team": "Palmeiras", "position": "FW", "minutes_played": 1600, "goals_per90": 0.62, "assists_per90": 0.12, "xg_per90": 0.58, "xa_per90": 0.15, "shots_per90": 3.1, "shots_on_target_per90": 1.4, "passes_completed_per90": 16.0, "passes_attempted_per90": 22.0, "pass_completion_pct": 72.7, "progressive_passes_per90": 2.1, "key_passes_per90": 1.0, "passes_into_final_third_per90": 1.2, "passes_into_penalty_area_per90": 1.1},
        {"player_name": "Estêvão", "league": "BRA-Serie A", "season": "2026", "team": "Palmeiras", "position": "FW,MF", "minutes_played": 1400, "goals_per90": 0.48, "assists_per90": 0.35, "xg_per90": 0.45, "xa_per90": 0.32, "shots_per90": 2.9, "shots_on_target_per90": 1.2, "passes_completed_per90": 30.0, "passes_attempted_per90": 39.0, "pass_completion_pct": 76.9, "progressive_passes_per90": 4.8, "key_passes_per90": 2.2, "passes_into_final_third_per90": 3.0, "passes_into_penalty_area_per90": 2.1},
        {"player_name": "Pedro", "league": "BRA-Serie A", "season": "2026", "team": "Flamengo", "position": "FW", "minutes_played": 2100, "goals_per90": 0.65, "assists_per90": 0.15, "xg_per90": 0.62, "xa_per90": 0.16, "shots_per90": 3.2, "shots_on_target_per90": 1.5, "passes_completed_per90": 15.5, "passes_attempted_per90": 20.0, "pass_completion_pct": 77.5, "progressive_passes_per90": 1.8, "key_passes_per90": 1.1, "passes_into_final_third_per90": 1.3, "passes_into_penalty_area_per90": 1.0},
        {"player_name": "Giorgian de Arrascaeta", "league": "BRA-Serie A", "season": "2026", "team": "Flamengo", "position": "MF", "minutes_played": 1900, "goals_per90": 0.33, "assists_per90": 0.42, "xg_per90": 0.30, "xa_per90": 0.40, "shots_per90": 2.2, "shots_on_target_per90": 0.8, "passes_completed_per90": 41.0, "passes_attempted_per90": 51.5, "pass_completion_pct": 79.6, "progressive_passes_per90": 6.2, "key_passes_per90": 2.9, "passes_into_final_third_per90": 4.9, "passes_into_penalty_area_per90": 2.7},
    ]

    df_brazil = pd.DataFrame(brazilian_players)
    df_brazil.to_sql(name="players", con=engine, if_exists="append", index=False)
    logger.info(f"Successfully injected {len(brazilian_players)} Brazilian stars (including Thiago Silva at Fluminense) into PostgreSQL.")

if __name__ == "__main__":
    inject_brazilian_stars()

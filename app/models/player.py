from sqlalchemy import Column, Float, Integer, String
from app.models.database import Base


class Player(Base):
    """SQLAlchemy model representing a player's statistical profile."""

    __tablename__ = "players"

    id = Column(Integer, primary_key=True, autoincrement=True)

    player_name = Column(String, index=True, nullable=False)
    league = Column(String, nullable=False)
    season = Column(String, nullable=False)
    team = Column(String, nullable=True)
    position = Column(String, nullable=True)
    minutes_played = Column(Float, nullable=False)

    # Standard & passing per-90 numerical metrics
    goals_per90 = Column(Float, default=0.0)
    assists_per90 = Column(Float, default=0.0)
    xg_per90 = Column(Float, default=0.0)
    xa_per90 = Column(Float, default=0.0)
    shots_per90 = Column(Float, default=0.0)
    shots_on_target_per90 = Column(Float, default=0.0)
    passes_completed_per90 = Column(Float, default=0.0)
    passes_attempted_per90 = Column(Float, default=0.0)
    pass_completion_pct = Column(Float, default=0.0)
    progressive_passes_per90 = Column(Float, default=0.0)
    key_passes_per90 = Column(Float, default=0.0)
    passes_into_final_third_per90 = Column(Float, default=0.0)
    passes_into_penalty_area_per90 = Column(Float, default=0.0)

    def to_dict(self):
        """Convert player record to dictionary representation."""
        return {
            "id": self.id,
            "player_name": self.player_name,
            "league": self.league,
            "season": self.season,
            "team": self.team,
            "position": self.position,
            "minutes_played": self.minutes_played,
            "metrics": {
                "goals_per90": self.goals_per90,
                "assists_per90": self.assists_per90,
                "xg_per90": self.xg_per90,
                "xa_per90": self.xa_per90,
                "shots_per90": self.shots_per90,
                "shots_on_target_per90": self.shots_on_target_per90,
                "passes_completed_per90": self.passes_completed_per90,
                "passes_attempted_per90": self.passes_attempted_per90,
                "pass_completion_pct": self.pass_completion_pct,
                "progressive_passes_per90": self.progressive_passes_per90,
                "key_passes_per90": self.key_passes_per90,
                "passes_into_final_third_per90": self.passes_into_final_third_per90,
                "passes_into_penalty_area_per90": self.passes_into_penalty_area_per90,
            },
        }

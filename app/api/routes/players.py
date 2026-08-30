from fastapi import APIRouter, HTTPException, Query
from app.services.similarity import similarity_engine

router = APIRouter(prefix="/api/v1/players", tags=["players"])


@router.get("/search")
def search_players(q: str = Query(..., min_length=1), limit: int = Query(default=10, ge=1, le=50)):
    """
    Search player names for autocomplete suggestions.
    """
    try:
        suggestions = similarity_engine.search_players(query=q, limit=limit)
        return {
            "status": "success",
            "data": suggestions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while searching: {str(e)}")


@router.get("/{player_name}/similar")
def get_similar_players(player_name: str, top_n: int = Query(default=5, ge=1, le=20)):
    """
    Retrieve top N players with the most similar statistical profiles to the target player.

    - **player_name**: Target player's name (case-insensitive substring match).
    - **top_n**: Number of recommendations to return (default: 5).
    """
    try:
        results = similarity_engine.find_similar_players(player_name=player_name, top_n=top_n)
        return {
            "status": "success",
            "data": results
        }
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")

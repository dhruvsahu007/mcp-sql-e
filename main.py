
from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
import sqlite3
from pydantic import BaseModel
import openai
import requests

app = FastMCP("cricket")

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

sqlite_db_path = os.getenv("SQLITE_DB_PATH")
conn = sqlite3.connect(sqlite_db_path)
cursor = conn.cursor()


async def execute_query(query: str) -> str:
    """Execute a query on the database"""
    cursor.execute(query)
    return cursor.fetchall()

class QueryResult(BaseModel):
    result: str
    query: str
    error: str = None

class PlayerStats(BaseModel):
    name: str
    runs: int
    wickets: int
    matches: int

class MatchAnalysis(BaseModel):
    match_id: str
    team1: str
    team2: str
    winner: str
    score: int

class TeamPerformance(BaseModel):
    team_name: str
    matches: int
    wins: int
    losses: int
    draws: int

class SeasonComparisons(BaseModel):
    season_year: str
    matches: int
    wins: int
    losses: int
    draws: int

class HeadToHead(BaseModel):
    team1_name: str
    team2_name: str
    matches: int
    wins: int
    losses: int
    draws: int

class QueryPlayerStats(BaseModel):
    player_name: str
    runs: int
    wickets: int
    matches: int 

async def get_player_stats(player_name: str) -> PlayerStats:
    """Get the player stats"""
    return await execute_query(f"SELECT * FROM player_stats WHERE player_name = '{player_name}'")

async def get_match_analysis(match_id: str) -> MatchAnalysis:
    """Get the match analysis"""
    return await execute_query(f"SELECT * FROM match_analysis WHERE match_id = '{match_id}'")

async def get_team_performance(team_name: str) -> TeamPerformance:
    """Get the team performance"""
    return await execute_query(f"SELECT * FROM team_performance WHERE team_name = '{team_name}'")

async def get_season_comparisons(season_year: str) -> SeasonComparisons:
    """Get the season comparisons"""
    return await execute_query(f"SELECT * FROM season_comparisons WHERE season_year = '{season_year}'")

async def get_head_to_head(team1_name: str, team2_name: str) -> HeadToHead:
    """Get the head to head"""
    return await execute_query(f"SELECT * FROM head_to_head WHERE team1_name = '{team1_name}' AND team2_name = '{team2_name}'")

@app.tool()
async def get_player_stats(player_name: str) -> PlayerStats:
    """Get the player stats"""
    return await get_player_stats(player_name)

@app.tool()
async def get_match_analysis(match_id: str) -> MatchAnalysis:
    """Get the match analysis"""
    return await get_match_analysis(match_id)

@app.tool()
async def get_team_performance(team_name: str) -> TeamPerformance:
    """Get the team performance"""
    return await get_team_performance(team_name)

@app.tool()
async def get_season_comparisons(season_year: str) -> SeasonComparisons:
    """Get the season comparisons"""
    return await get_season_comparisons(season_year)

@app.tool()
async def get_head_to_head(team1_name: str, team2_name: str) -> HeadToHead:
    """Get the head to head"""
    return await get_head_to_head(team1_name, team2_name)


if __name__ == "__main__":
    app.run()

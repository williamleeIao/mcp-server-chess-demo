from mcp.server.fastmcp import FastMCP

from .chess_api import get_player_profile, get_player_stats

mcp = FastMCP("Chess.com")


@mcp.tool()
def get_chess_plater_profile(user_name:str):
    """Get the public profile for a chess.com player by user name"""
    return get_player_profile(user_name= user_name)

@mcp.tool()
def get_chess_plater_stats(user_name:str):
    """Get the public profile for a chess.com player by user name"""
    return get_player_stats(user_name= user_name)

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
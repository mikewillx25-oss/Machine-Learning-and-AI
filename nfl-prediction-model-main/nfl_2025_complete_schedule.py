"""
Complete 2025 NFL Season Schedule - All 18 Weeks
Format ready for predict_multiple_games function
"""

# Week 1 - September 4-8, 2025
week1_games = """
(Away) Dallas Cowboys vs. (Home) Philadelphia Eagles
(Away) Kansas City Chiefs vs. (Home) Los Angeles Chargers
(Away) Las Vegas Raiders vs. (Home) New England Patriots
(Away) Pittsburgh Steelers vs. (Home) New York Jets
(Away) Miami Dolphins vs. (Home) Indianapolis Colts
(Away) Arizona Cardinals vs. (Home) New Orleans Saints
(Away) New York Giants vs. (Home) Washington Commanders
(Away) Carolina Panthers vs. (Home) Jacksonville Jaguars
(Away) Cincinnati Bengals vs. (Home) Cleveland Browns
(Away) Tampa Bay Buccaneers vs. (Home) Atlanta Falcons
(Away) Tennessee Titans vs. (Home) Denver Broncos
(Away) San Francisco 49ers vs. (Home) Seattle Seahawks
(Away) Detroit Lions vs. (Home) Green Bay Packers
(Away) Houston Texans vs. (Home) Los Angeles Rams
(Away) Baltimore Ravens vs. (Home) Buffalo Bills
(Away) Minnesota Vikings vs. (Home) Chicago Bears
"""

# Week 2 - September 11-15, 2025
week2_games = """
(Away) Washington Commanders vs. (Home) Green Bay Packers
(Away) Jacksonville Jaguars vs. (Home) Cincinnati Bengals
(Away) Buffalo Bills vs. (Home) New York Jets
(Away) New England Patriots vs. (Home) Miami Dolphins
(Away) Los Angeles Rams vs. (Home) Tennessee Titans
(Away) Cleveland Browns vs. (Home) Baltimore Ravens
(Away) San Francisco 49ers vs. (Home) New Orleans Saints
(Away) New York Giants vs. (Home) Dallas Cowboys
(Away) Seattle Seahawks vs. (Home) Pittsburgh Steelers
(Away) Chicago Bears vs. (Home) Detroit Lions
(Away) Denver Broncos vs. (Home) Indianapolis Colts
(Away) Carolina Panthers vs. (Home) Arizona Cardinals
(Away) Philadelphia Eagles vs. (Home) Kansas City Chiefs
(Away) Atlanta Falcons vs. (Home) Minnesota Vikings
(Away) Tampa Bay Buccaneers vs. (Home) Houston Texans
(Away) Los Angeles Chargers vs. (Home) Las Vegas Raiders
"""

# Week 3 - September 18-22, 2025
week3_games = """
(Away) Miami Dolphins vs. (Home) Buffalo Bills
(Away) Pittsburgh Steelers vs. (Home) New England Patriots
(Away) Houston Texans vs. (Home) Jacksonville Jaguars
(Away) Indianapolis Colts vs. (Home) Tennessee Titans
(Away) Cincinnati Bengals vs. (Home) Minnesota Vikings
(Away) New York Jets vs. (Home) Tampa Bay Buccaneers
(Away) Green Bay Packers vs. (Home) Cleveland Browns
(Away) Las Vegas Raiders vs. (Home) Washington Commanders
(Away) Atlanta Falcons vs. (Home) Carolina Panthers
(Away) Los Angeles Rams vs. (Home) Philadelphia Eagles
(Away) New Orleans Saints vs. (Home) Seattle Seahawks
(Away) Denver Broncos vs. (Home) Los Angeles Chargers
(Away) Dallas Cowboys vs. (Home) Chicago Bears
(Away) Arizona Cardinals vs. (Home) San Francisco 49ers
(Away) Kansas City Chiefs vs. (Home) New York Giants
(Away) Detroit Lions vs. (Home) Baltimore Ravens
"""

# Week 4 - September 25-29, 2025
week4_games = """
(Away) Seattle Seahawks vs. (Home) Arizona Cardinals
(Away) Minnesota Vikings vs. (Home) Pittsburgh Steelers
(Away) New Orleans Saints vs. (Home) Buffalo Bills
(Away) Washington Commanders vs. (Home) Atlanta Falcons
(Away) Los Angeles Chargers vs. (Home) New York Giants
(Away) Tennessee Titans vs. (Home) Houston Texans
(Away) Cleveland Browns vs. (Home) Detroit Lions
(Away) Carolina Panthers vs. (Home) New England Patriots
(Away) Philadelphia Eagles vs. (Home) Tampa Bay Buccaneers
(Away) Jacksonville Jaguars vs. (Home) San Francisco 49ers
(Away) Indianapolis Colts vs. (Home) Los Angeles Rams
(Away) Baltimore Ravens vs. (Home) Kansas City Chiefs
(Away) Chicago Bears vs. (Home) Las Vegas Raiders
(Away) Green Bay Packers vs. (Home) Dallas Cowboys
(Away) New York Jets vs. (Home) Miami Dolphins
(Away) Cincinnati Bengals vs. (Home) Denver Broncos
"""

# Week 5 - October 2-6, 2025
week5_games = """
(Away) San Francisco 49ers vs. (Home) Los Angeles Rams
(Away) Minnesota Vikings vs. (Home) Cleveland Browns
(Away) New York Giants vs. (Home) New Orleans Saints
(Away) Denver Broncos vs. (Home) Philadelphia Eagles
(Away) Houston Texans vs. (Home) Baltimore Ravens
(Away) Dallas Cowboys vs. (Home) New York Jets
(Away) Las Vegas Raiders vs. (Home) Indianapolis Colts
(Away) Miami Dolphins vs. (Home) Carolina Panthers
(Away) Tennessee Titans vs. (Home) Arizona Cardinals
(Away) Tampa Bay Buccaneers vs. (Home) Seattle Seahawks
(Away) Washington Commanders vs. (Home) Los Angeles Chargers
(Away) Detroit Lions vs. (Home) Cincinnati Bengals
(Away) New England Patriots vs. (Home) Buffalo Bills
(Away) Kansas City Chiefs vs. (Home) Jacksonville Jaguars
"""

# Week 6 - October 9-13, 2025
week6_games = """
(Away) Philadelphia Eagles vs. (Home) New York Giants
(Away) Denver Broncos vs. (Home) New York Jets
(Away) Cleveland Browns vs. (Home) Pittsburgh Steelers
(Away) Los Angeles Chargers vs. (Home) Miami Dolphins
(Away) San Francisco 49ers vs. (Home) Tampa Bay Buccaneers
(Away) Seattle Seahawks vs. (Home) Jacksonville Jaguars
(Away) Dallas Cowboys vs. (Home) Carolina Panthers
(Away) Los Angeles Rams vs. (Home) Baltimore Ravens
(Away) Arizona Cardinals vs. (Home) Indianapolis Colts
(Away) Tennessee Titans vs. (Home) Las Vegas Raiders
(Away) Cincinnati Bengals vs. (Home) Green Bay Packers
(Away) New England Patriots vs. (Home) New Orleans Saints
(Away) Detroit Lions vs. (Home) Kansas City Chiefs
(Away) Chicago Bears vs. (Home) Washington Commanders
(Away) Buffalo Bills vs. (Home) Atlanta Falcons
"""

# Week 7 - October 16-20, 2025
week7_games = """
(Away) Pittsburgh Steelers vs. (Home) Cincinnati Bengals
(Away) Los Angeles Rams vs. (Home) Jacksonville Jaguars
(Away) New England Patriots vs. (Home) Tennessee Titans
(Away) Miami Dolphins vs. (Home) Cleveland Browns
(Away) Las Vegas Raiders vs. (Home) Kansas City Chiefs
(Away) Carolina Panthers vs. (Home) New York Jets
(Away) New Orleans Saints vs. (Home) Chicago Bears
(Away) Philadelphia Eagles vs. (Home) Minnesota Vikings
(Away) New York Giants vs. (Home) Denver Broncos
(Away) Indianapolis Colts vs. (Home) Los Angeles Chargers
(Away) Washington Commanders vs. (Home) Dallas Cowboys
(Away) Green Bay Packers vs. (Home) Arizona Cardinals
(Away) Atlanta Falcons vs. (Home) San Francisco 49ers
(Away) Tampa Bay Buccaneers vs. (Home) Detroit Lions
(Away) Houston Texans vs. (Home) Seattle Seahawks
"""

# Week 8 - October 23-27, 2025
week8_games = """
(Away) Minnesota Vikings vs. (Home) Los Angeles Chargers
(Away) New York Jets vs. (Home) Cincinnati Bengals
(Away) Chicago Bears vs. (Home) Baltimore Ravens
(Away) Miami Dolphins vs. (Home) Atlanta Falcons
(Away) Cleveland Browns vs. (Home) New England Patriots
(Away) New York Giants vs. (Home) Philadelphia Eagles
(Away) Buffalo Bills vs. (Home) Carolina Panthers
(Away) San Francisco 49ers vs. (Home) Houston Texans
(Away) Tampa Bay Buccaneers vs. (Home) New Orleans Saints
(Away) Dallas Cowboys vs. (Home) Denver Broncos
(Away) Tennessee Titans vs. (Home) Indianapolis Colts
(Away) Green Bay Packers vs. (Home) Pittsburgh Steelers
(Away) Washington Commanders vs. (Home) Kansas City Chiefs
"""

# Week 9 - October 30 - November 3, 2025
week9_games = """
(Away) Baltimore Ravens vs. (Home) Miami Dolphins
(Away) Indianapolis Colts vs. (Home) Pittsburgh Steelers
(Away) Atlanta Falcons vs. (Home) New England Patriots
(Away) Chicago Bears vs. (Home) Cincinnati Bengals
(Away) Los Angeles Chargers vs. (Home) Tennessee Titans
(Away) San Francisco 49ers vs. (Home) New York Giants
(Away) Carolina Panthers vs. (Home) Green Bay Packers
(Away) Denver Broncos vs. (Home) Houston Texans
(Away) Minnesota Vikings vs. (Home) Detroit Lions
(Away) Jacksonville Jaguars vs. (Home) Las Vegas Raiders
(Away) New Orleans Saints vs. (Home) Los Angeles Rams
(Away) Kansas City Chiefs vs. (Home) Buffalo Bills
(Away) Seattle Seahawks vs. (Home) Washington Commanders
(Away) Arizona Cardinals vs. (Home) Dallas Cowboys
"""

# Week 10 - November 6-10, 2025
week10_games = """
(Away) Las Vegas Raiders vs. (Home) Denver Broncos
(Away) Atlanta Falcons vs. (Home) Indianapolis Colts
(Away) Jacksonville Jaguars vs. (Home) Houston Texans
(Away) Buffalo Bills vs. (Home) Miami Dolphins
(Away) New England Patriots vs. (Home) Tampa Bay Buccaneers
(Away) Cleveland Browns vs. (Home) New York Jets
(Away) New York Giants vs. (Home) Chicago Bears
(Away) New Orleans Saints vs. (Home) Carolina Panthers
(Away) Baltimore Ravens vs. (Home) Minnesota Vikings
(Away) Arizona Cardinals vs. (Home) Seattle Seahawks
(Away) Los Angeles Rams vs. (Home) San Francisco 49ers
(Away) Detroit Lions vs. (Home) Washington Commanders
(Away) Pittsburgh Steelers vs. (Home) Los Angeles Chargers
(Away) Philadelphia Eagles vs. (Home) Green Bay Packers
"""

# Week 11 - November 13-17, 2025
week11_games = """
(Away) New York Jets vs. (Home) New England Patriots
(Away) Washington Commanders vs. (Home) Miami Dolphins
(Away) Tampa Bay Buccaneers vs. (Home) Buffalo Bills
(Away) Los Angeles Chargers vs. (Home) Jacksonville Jaguars
(Away) Cincinnati Bengals vs. (Home) Pittsburgh Steelers
(Away) Carolina Panthers vs. (Home) Atlanta Falcons
(Away) Green Bay Packers vs. (Home) New York Giants
(Away) Chicago Bears vs. (Home) Minnesota Vikings
(Away) Houston Texans vs. (Home) Tennessee Titans
(Away) San Francisco 49ers vs. (Home) Arizona Cardinals
(Away) Seattle Seahawks vs. (Home) Los Angeles Rams
(Away) Kansas City Chiefs vs. (Home) Denver Broncos
(Away) Baltimore Ravens vs. (Home) Cleveland Browns
(Away) Detroit Lions vs. (Home) Philadelphia Eagles
(Away) Dallas Cowboys vs. (Home) Las Vegas Raiders
"""

# Week 12 - November 20-24, 2025
week12_games = """
(Away) Buffalo Bills vs. (Home) Houston Texans
(Away) New England Patriots vs. (Home) Cincinnati Bengals
(Away) Pittsburgh Steelers vs. (Home) Chicago Bears
(Away) Indianapolis Colts vs. (Home) Kansas City Chiefs
(Away) New York Jets vs. (Home) Baltimore Ravens
(Away) New York Giants vs. (Home) Detroit Lions
(Away) Seattle Seahawks vs. (Home) Tennessee Titans
(Away) Minnesota Vikings vs. (Home) Green Bay Packers
(Away) Cleveland Browns vs. (Home) Las Vegas Raiders
(Away) Jacksonville Jaguars vs. (Home) Arizona Cardinals
(Away) Atlanta Falcons vs. (Home) New Orleans Saints
(Away) Philadelphia Eagles vs. (Home) Dallas Cowboys
(Away) Tampa Bay Buccaneers vs. (Home) Los Angeles Rams
(Away) Carolina Panthers vs. (Home) San Francisco 49ers
"""

# Week 13 - November 27 - December 1, 2025
week13_games = """
(Away) Green Bay Packers vs. (Home) Detroit Lions
(Away) Kansas City Chiefs vs. (Home) Dallas Cowboys
(Away) Cincinnati Bengals vs. (Home) Baltimore Ravens
(Away) Chicago Bears vs. (Home) Philadelphia Eagles
(Away) San Francisco 49ers vs. (Home) Cleveland Browns
(Away) Jacksonville Jaguars vs. (Home) Tennessee Titans
(Away) Houston Texans vs. (Home) Indianapolis Colts
(Away) Arizona Cardinals vs. (Home) Tampa Bay Buccaneers
(Away) New Orleans Saints vs. (Home) Miami Dolphins
(Away) Atlanta Falcons vs. (Home) New York Jets
(Away) Los Angeles Rams vs. (Home) Carolina Panthers
(Away) Minnesota Vikings vs. (Home) Seattle Seahawks
(Away) Buffalo Bills vs. (Home) Pittsburgh Steelers
(Away) Las Vegas Raiders vs. (Home) Los Angeles Chargers
(Away) Denver Broncos vs. (Home) Washington Commanders
(Away) New York Giants vs. (Home) New England Patriots
"""

# Week 14 - December 4-8, 2025
week14_games = """
(Away) Dallas Cowboys vs. (Home) Detroit Lions
(Away) Indianapolis Colts vs. (Home) Jacksonville Jaguars
(Away) New Orleans Saints vs. (Home) Tampa Bay Buccaneers
(Away) Miami Dolphins vs. (Home) New York Jets
(Away) Pittsburgh Steelers vs. (Home) Baltimore Ravens
(Away) Seattle Seahawks vs. (Home) Atlanta Falcons
(Away) Tennessee Titans vs. (Home) Cleveland Browns
(Away) Washington Commanders vs. (Home) Minnesota Vikings
(Away) Chicago Bears vs. (Home) Green Bay Packers
(Away) Denver Broncos vs. (Home) Las Vegas Raiders
(Away) Los Angeles Rams vs. (Home) Arizona Cardinals
(Away) Cincinnati Bengals vs. (Home) Buffalo Bills
(Away) Houston Texans vs. (Home) Kansas City Chiefs
(Away) Philadelphia Eagles vs. (Home) Los Angeles Chargers
"""

# Week 15 - December 11-15, 2025
week15_games = """
(Away) Atlanta Falcons vs. (Home) Tampa Bay Buccaneers
(Away) Los Angeles Chargers vs. (Home) Kansas City Chiefs
(Away) Buffalo Bills vs. (Home) New England Patriots
(Away) New York Jets vs. (Home) Jacksonville Jaguars
(Away) Baltimore Ravens vs. (Home) Cincinnati Bengals
(Away) Las Vegas Raiders vs. (Home) Philadelphia Eagles
(Away) Arizona Cardinals vs. (Home) Houston Texans
(Away) Washington Commanders vs. (Home) New York Giants
(Away) Cleveland Browns vs. (Home) Chicago Bears
(Away) Detroit Lions vs. (Home) Los Angeles Rams
(Away) Tennessee Titans vs. (Home) San Francisco 49ers
(Away) Carolina Panthers vs. (Home) New Orleans Saints
(Away) Green Bay Packers vs. (Home) Denver Broncos
(Away) Indianapolis Colts vs. (Home) Seattle Seahawks
(Away) Minnesota Vikings vs. (Home) Dallas Cowboys
(Away) Miami Dolphins vs. (Home) Pittsburgh Steelers
"""

# Week 16 - December 18-22, 2025
week16_games = """
(Away) Los Angeles Rams vs. (Home) Seattle Seahawks
(Away) Green Bay Packers vs. (Home) Chicago Bears
(Away) Philadelphia Eagles vs. (Home) Washington Commanders
(Away) Kansas City Chiefs vs. (Home) Tennessee Titans
(Away) New York Jets vs. (Home) New Orleans Saints
(Away) New England Patriots vs. (Home) Baltimore Ravens
(Away) Buffalo Bills vs. (Home) Cleveland Browns
(Away) Tampa Bay Buccaneers vs. (Home) Carolina Panthers
(Away) Minnesota Vikings vs. (Home) New York Giants
(Away) Los Angeles Chargers vs. (Home) Dallas Cowboys
(Away) Atlanta Falcons vs. (Home) Arizona Cardinals
(Away) Jacksonville Jaguars vs. (Home) Denver Broncos
(Away) Pittsburgh Steelers vs. (Home) Detroit Lions
(Away) Las Vegas Raiders vs. (Home) Houston Texans
(Away) Cincinnati Bengals vs. (Home) Miami Dolphins
(Away) San Francisco 49ers vs. (Home) Indianapolis Colts
"""

# Week 17 - December 25-29, 2025
week17_games = """
(Away) Dallas Cowboys vs. (Home) Washington Commanders
(Away) Detroit Lions vs. (Home) Minnesota Vikings
(Away) Denver Broncos vs. (Home) Kansas City Chiefs
(Away) New York Giants vs. (Home) Las Vegas Raiders
(Away) Houston Texans vs. (Home) Los Angeles Chargers
(Away) Arizona Cardinals vs. (Home) Cincinnati Bengals
(Away) Baltimore Ravens vs. (Home) Green Bay Packers
(Away) Seattle Seahawks vs. (Home) Carolina Panthers
(Away) New Orleans Saints vs. (Home) Tennessee Titans
(Away) Pittsburgh Steelers vs. (Home) Cleveland Browns
(Away) New England Patriots vs. (Home) New York Jets
(Away) Jacksonville Jaguars vs. (Home) Indianapolis Colts
(Away) Tampa Bay Buccaneers vs. (Home) Miami Dolphins
(Away) Philadelphia Eagles vs. (Home) Buffalo Bills
(Away) Chicago Bears vs. (Home) San Francisco 49ers
(Away) Los Angeles Rams vs. (Home) Atlanta Falcons
"""

# Week 18 - January 4, 2026 (Final Week - All division games)
week18_games = """
(Away) New York Jets vs. (Home) Buffalo Bills
(Away) Kansas City Chiefs vs. (Home) Los Angeles Chargers
(Away) Baltimore Ravens vs. (Home) Pittsburgh Steelers
(Away) Cleveland Browns vs. (Home) Cincinnati Bengals
(Away) Miami Dolphins vs. (Home) New England Patriots
(Away) Tennessee Titans vs. (Home) Jacksonville Jaguars
(Away) Los Angeles Chargers vs. (Home) Denver Broncos
(Away) Indianapolis Colts vs. (Home) Houston Texans
(Away) Detroit Lions vs. (Home) Chicago Bears
(Away) Green Bay Packers vs. (Home) Minnesota Vikings
(Away) New Orleans Saints vs. (Home) Atlanta Falcons
(Away) Seattle Seahawks vs. (Home) San Francisco 49ers
(Away) Washington Commanders vs. (Home) Philadelphia Eagles
(Away) Dallas Cowboys vs. (Home) New York Giants
(Away) Carolina Panthers vs. (Home) Tampa Bay Buccaneers
(Away) Arizona Cardinals vs. (Home) Los Angeles Rams
"""

# Dictionary to access any week easily
all_weeks = {
    1: week1_games,
    2: week2_games,
    3: week3_games,
    4: week4_games,
    5: week5_games,
    6: week6_games,
    7: week7_games,
    8: week8_games,
    9: week9_games,
    10: week10_games,
    11: week11_games,
    12: week12_games,
    13: week13_games,
    14: week14_games,
    15: week15_games,
    16: week16_games,
    17: week17_games,
    18: week18_games
}

# Convenience function to predict any week
def predict_week(predictor, weekly_data, week_number, season=2025, show_details=True):
    """
    Predict all games for a specific week
    
    Args:
        predictor: Trained NFLGamePredictor instance
        weekly_data: Weekly data DataFrame
        week_number: Week number (1-18)
        season: Season year (default 2025)
        show_details: Show detailed output
    
    Returns:
        DataFrame with predictions
    """
    if week_number not in all_weeks:
        print(f"Invalid week number. Please choose 1-18.")
        return None
    
    games_text = all_weeks[week_number]
    
    # Import the predict_multiple_games function
    from working_predict_multiple_games import predict_multiple_games
    
    return predict_multiple_games(
        predictor=predictor,
        games_text=games_text,
        weekly_data=weekly_data,
        season=season,
        week=week_number,
        show_details=show_details
    )


# Usage examples
if __name__ == "__main__":
    print("2025 NFL SEASON SCHEDULE LOADED")
    print("="*60)
    print("\nAll 18 weeks of games are ready in the correct format!")
    print("\nUsage:")
    print("  # Predict Week 3:")
    print("  results = predict_multiple_games(predictor, week3_games, weekly_data, 2025, 3)")
    print("\n  # Or use the convenience function:")
    print("  results = predict_week(predictor, weekly_data, week_number=3)")
    print("\n  # Access any week's games:")
    print("  print(all_weeks[5])  # Shows Week 5 games")
    print("\nWeeks with special games:")
    print("  - Week 1: Season opener (Cowboys @ Eagles)")
    print("  - Week 4: International game in Dublin")
    print("  - Week 13: Thanksgiving (3 games)")
    print("  - Week 13: Black Friday (Bears @ Eagles)")
    print("  - Week 17: Christmas games (3 games)")
    print("  - Week 18: Final week (all division matchups)")

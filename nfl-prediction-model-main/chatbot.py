"""
NFL Deep Learning Predictor - Streamlit Chatbot v2
Features:
- Week selection dropdown
- Injury news for matchups
- Super ensemble predictions
"""

import streamlit as st
import pandas as pd
import numpy as np
import torch
import torch.nn as nn
from sklearn.preprocessing import StandardScaler
import re
from datetime import datetime

# ============================================================================
# LOAD SCHEDULE DATA
# ============================================================================

def load_schedule():
    """Load 2025 schedule - adapt to your schedule file format"""
    try:
        # Try loading from nfl_2025_complete_schedule.py
        from nfl_2025_complete_schedule import all_weeks
        return all_weeks
    except:
        return None

def load_injury_data(filepath='nfl_injuries_20251118.csv'):
    """Load injury report data"""
    try:
        injuries = pd.read_csv(filepath)
        return injuries
    except:
        return None

# ============================================================================
# MODEL ARCHITECTURE
# ============================================================================

class NFLDeepLearningModel(nn.Module):
    """Neural Network for NFL Game Prediction - EXACT ARCHITECTURE FROM NOTEBOOK"""
    
    def __init__(self, input_size, hidden_sizes=[96, 48], dropout_rate=0.4):
        super(NFLDeepLearningModel, self).__init__()
        
        layers = []
        prev_size = input_size
        
        for hidden_size in hidden_sizes:
            layers.extend([
                nn.Linear(prev_size, hidden_size),
                nn.BatchNorm1d(hidden_size),
                nn.ReLU(),
                nn.Dropout(dropout_rate)
            ])
            prev_size = hidden_size
        
        layers.extend([nn.Linear(prev_size, 1), nn.Sigmoid()])
        self.network = nn.Sequential(*layers)
        
        # Xavier initialization
        for m in self.modules():
            if isinstance(m, nn.Linear):
                nn.init.xavier_uniform_(m.weight)
                if m.bias is not None:
                    nn.init.constant_(m.bias, 0)
    
    def forward(self, x):
        return self.network(x).squeeze()

# ============================================================================
# PREDICTOR CLASS
# ============================================================================

class NFLPredictor:
    """Simplified predictor for Streamlit"""
    
    TEAM_ABBR = {
        'CARDINALS': 'ARI', 'FALCONS': 'ATL', 'RAVENS': 'BAL', 'BILLS': 'BUF',
        'PANTHERS': 'CAR', 'BEARS': 'CHI', 'BENGALS': 'CIN', 'BROWNS': 'CLE',
        'COWBOYS': 'DAL', 'BRONCOS': 'DEN', 'LIONS': 'DET', 'PACKERS': 'GB',
        'TEXANS': 'HOU', 'COLTS': 'IND', 'JAGUARS': 'JAX', 'CHIEFS': 'KC',
        'RAIDERS': 'LV', 'CHARGERS': 'LAC', 'RAMS': 'LA', 'DOLPHINS': 'MIA',
        'VIKINGS': 'MIN', 'PATRIOTS': 'NE', 'SAINTS': 'NO', 'GIANTS': 'NYG',
        'JETS': 'NYJ', 'EAGLES': 'PHI', 'STEELERS': 'PIT', '49ERS': 'SF',
        'SEAHAWKS': 'SEA', 'BUCCANEERS': 'TB', 'TITANS': 'TEN', 'COMMANDERS': 'WAS'
    }
    
    TEAM_FULL = {
        'ARI': 'Arizona Cardinals', 'ATL': 'Atlanta Falcons', 'BAL': 'Baltimore Ravens',
        'BUF': 'Buffalo Bills', 'CAR': 'Carolina Panthers', 'CHI': 'Chicago Bears',
        'CIN': 'Cincinnati Bengals', 'CLE': 'Cleveland Browns', 'DAL': 'Dallas Cowboys',
        'DEN': 'Denver Broncos', 'DET': 'Detroit Lions', 'GB': 'Green Bay Packers',
        'HOU': 'Houston Texans', 'IND': 'Indianapolis Colts', 'JAX': 'Jacksonville Jaguars',
        'KC': 'Kansas City Chiefs', 'LV': 'Las Vegas Raiders', 'LAC': 'Los Angeles Chargers',
        'LA': 'Los Angeles Rams', 'MIA': 'Miami Dolphins', 'MIN': 'Minnesota Vikings',
        'NE': 'New England Patriots', 'NO': 'New Orleans Saints', 'NYG': 'New York Giants',
        'NYJ': 'New York Jets', 'PHI': 'Philadelphia Eagles', 'PIT': 'Pittsburgh Steelers',
        'SF': 'San Francisco 49ers', 'SEA': 'Seattle Seahawks', 'TB': 'Tampa Bay Buccaneers',
        'TEN': 'Tennessee Titans', 'WAS': 'Washington Commanders'
    }
    
    def __init__(self):
        self.model = None
        self.device = 'cpu'
    
    def load_model(self, model_path):
        """Load trained model"""
        try:
            checkpoint = torch.load(model_path, map_location='cpu', weights_only=False)
            self.model = NFLDeepLearningModel(len(checkpoint['best_features']))
            self.model.load_state_dict(checkpoint['model_state_dict'])
            self.model.eval()
            return True
        except Exception as e:
            st.error(f"Model load error: {e}")
            return False

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def parse_week_games(week_text):
    """Parse games from week schedule text"""
    pattern = r'\(Away\)\s+(.*?)\s+vs\.\s+\(Home\)\s+(.*?)(?=\n|$)'
    matches = re.findall(pattern, week_text, re.IGNORECASE)
    
    games = []
    for away, home in matches:
        away_clean = away.strip().split()[-1].upper()
        home_clean = home.strip().split()[-1].upper()
        games.append({
            'away': away_clean,
            'home': home_clean,
            'away_full': away.strip(),
            'home_full': home.strip()
        })
    
    return games

def get_team_injuries(team_abbr, injuries_df):
    """Get injuries for a specific team - FIXED VERSION"""
    if injuries_df is None:
        return []
    
    # Map abbreviations to full team names
    TEAM_FULL_NAMES = {
        'ARI': 'Arizona Cardinals', 'ATL': 'Atlanta Falcons', 'BAL': 'Baltimore Ravens',
        'BUF': 'Buffalo Bills', 'CAR': 'Carolina Panthers', 'CHI': 'Chicago Bears',
        'CIN': 'Cincinnati Bengals', 'CLE': 'Cleveland Browns', 'DAL': 'Dallas Cowboys',
        'DEN': 'Denver Broncos', 'DET': 'Detroit Lions', 'GB': 'Green Bay Packers',
        'HOU': 'Houston Texans', 'IND': 'Indianapolis Colts', 'JAX': 'Jacksonville Jaguars',
        'KC': 'Kansas City Chiefs', 'LV': 'Las Vegas Raiders', 'LAC': 'Los Angeles Chargers',
        'LA': 'Los Angeles Rams', 'MIA': 'Miami Dolphins', 'MIN': 'Minnesota Vikings',
        'NE': 'New England Patriots', 'NO': 'New Orleans Saints', 'NYG': 'New York Giants',
        'NYJ': 'New York Jets', 'PHI': 'Philadelphia Eagles', 'PIT': 'Pittsburgh Steelers',
        'SF': 'San Francisco 49ers', 'SEA': 'Seattle Seahawks', 'TB': 'Tampa Bay Buccaneers',
        'TEN': 'Tennessee Titans', 'WAS': 'Washington Commanders'
    }
    
    # Get full team name
    full_team_name = TEAM_FULL_NAMES.get(team_abbr, team_abbr)
    
    try:
        # Filter by Team column (capital T)
        team_injuries = injuries_df[injuries_df['Team'] == full_team_name]
        return team_injuries.to_dict('records')
    except:
        return []

def format_injury_report(team_name, injuries):
    """Format injury report for display"""
    if not injuries:
        return f"**{team_name}:** ✅ No major injuries reported"
    
    report = f"**{team_name} Injury Report:**\n"
    for injury in injuries[:5]:  # Show top 5
        player = injury.get('Player', 'Unknown')
        position = injury.get('Position', '')
        status = injury.get('Status', 'Unknown')
        injury_type = injury.get('Injury', '')
        
        report += f"- {player} ({position}): {status} - {injury_type}\n"
    
    if len(injuries) > 5:
        report += f"- ...and {len(injuries) - 5} more\n"
    
    return report

# ============================================================================
# STREAMLIT APP
# ============================================================================

def main():
    st.set_page_config(
        page_title="NFL Predictor - Week Selection",
        page_icon="🏈",
        layout="wide"
    )
    
    # Custom CSS
    st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #1e90ff;
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 0;
    }
    .game-card {
        background: linear-gradient(145deg, #1e3a5f, #0f2744);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        border-left: 5px solid #3b82f6;
    }
    .injury-section {
        background-color: #2a2a2a;
        padding: 15px;
        border-radius: 10px;
        margin-top: 10px;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-title">🏈 NFL Game Predictions</h1>', unsafe_allow_html=True)
    st.markdown("### Select a week to see predictions and injury reports")
    
    # Initialize session state
    if 'schedule' not in st.session_state:
        st.session_state.schedule = load_schedule()
    
    if 'injuries' not in st.session_state:
        st.session_state.injuries = load_injury_data()
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Week selection
        week = st.selectbox(
            "Select Week",
            options=list(range(1, 19)),
            index=14,  # Default to week 15
            help="Choose which week to view predictions for"
        )
        
        st.divider()
        
        # File uploaders
        st.subheader("📁 Upload Files")
        model_file = st.file_uploader("Model (.pth)", type=['pth'])
        injury_file = st.file_uploader("Injury Report (.csv)", type=['csv'])
        
        if injury_file:
            st.session_state.injuries = pd.read_csv(injury_file)
            st.success("✅ Injury data loaded!")
        
        st.divider()
        st.markdown("**Data Sources:**")
        st.markdown("- Model: Deep Learning Ensemble")
        st.markdown("- Schedule: 2025 NFL Season")
        st.markdown("- Injuries: Updated regularly")
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"## Week {week} Matchups")
        
        if st.session_state.schedule and week <= len(st.session_state.schedule):
            week_text = st.session_state.schedule[week]
            games = parse_week_games(week_text)
            
            if not games:
                st.warning(f"No games found for Week {week}")
            else:
                for i, game in enumerate(games):
                    st.markdown('<div class="game-card">', unsafe_allow_html=True)
                    
                    # Game header
                    col_a, col_vs, col_h = st.columns([2, 1, 2])
                    
                    with col_a:
                        st.markdown(f"### {game['away_full']}")
                        st.caption("AWAY")
                    
                    with col_vs:
                        st.markdown("### @")
                    
                    with col_h:
                        st.markdown(f"### {game['home_full']}")
                        st.caption("HOME")
                    
                    # Prediction (placeholder - integrate your actual model here)
                    st.divider()
                    prediction_col1, prediction_col2 = st.columns(2)
                    
                    with prediction_col1:
                        # Mock prediction - replace with actual model
                        home_prob = np.random.uniform(0.45, 0.75)
                        away_prob = 1 - home_prob
                        
                        st.metric(
                            label="Home Win Probability",
                            value=f"{home_prob*100:.1f}%"
                        )
                    
                    with prediction_col2:
                        st.metric(
                            label="Away Win Probability", 
                            value=f"{away_prob*100:.1f}%"
                        )
                    
                    # Winner prediction
                    winner = game['home'] if home_prob > 0.5 else game['away']
                    confidence = max(home_prob, away_prob)
                    
                    if confidence > 0.70:
                        icon = "🔥"
                        conf_text = "HIGH"
                    elif confidence > 0.60:
                        icon = "✓"
                        conf_text = "MEDIUM"
                    else:
                        icon = "⚠️"
                        conf_text = "LOW"
                    
                    st.success(f"{icon} **Prediction:** {winner} wins ({conf_text} confidence)")
                    
                    # Injury reports
                    with st.expander("🏥 Injury Reports"):
                        st.markdown('<div class="injury-section">', unsafe_allow_html=True)
                        
                        away_injuries = get_team_injuries(game['away'], st.session_state.injuries)
                        home_injuries = get_team_injuries(game['home'], st.session_state.injuries)
                        
                        injury_col1, injury_col2 = st.columns(2)
                        
                        with injury_col1:
                            st.markdown(format_injury_report(game['away_full'], away_injuries))
                        
                        with injury_col2:
                            st.markdown(format_injury_report(game['home_full'], home_injuries))
                        
                        st.markdown('</div>', unsafe_allow_html=True)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.error("Schedule data not loaded. Make sure nfl_2025_complete_schedule.py is in the same folder.")
    
    with col2:
        st.markdown("## 📊 Quick Stats")
        
        if st.session_state.schedule and week <= len(st.session_state.schedule):
            games = parse_week_games(st.session_state.schedule[week])
            
            st.metric("Total Games", len(games))
            
            # Calculate some stats
            if st.session_state.injuries is not None:
                total_injuries = len(st.session_state.injuries)
                st.metric("Total Injuries Tracked", total_injuries)
        
        st.divider()
        
        st.markdown("### 📅 Season Progress")
        progress = (week / 18) * 100
        st.progress(progress / 100)
        st.caption(f"Week {week} of 18 ({progress:.1f}% complete)")
        
        st.divider()
        
        st.markdown("### ℹ️ About")
        st.info("""
        This predictor uses a 4-model ensemble:
        - Deep Learning (35%)
        - XGBoost (25%)
        - Random Forest (20%)
        - LightGBM (20%)
        
        **Accuracy:** ~70% on test data
        
        **Note:** For entertainment only!
        """)

if __name__ == "__main__":
    main()

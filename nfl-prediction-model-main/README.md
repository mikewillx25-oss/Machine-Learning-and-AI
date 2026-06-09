# 🏈 NFL Game Predictor

Deep learning ensemble model for predicting NFL game outcomes. Built with PyTorch and Streamlit.

## 🎯 What It Does

Predicts NFL game winners using Deep Learning

## 🚀 Quick Start

### Install Dependencies
```bash
pip install streamlit pandas numpy torch scikit-learn xgboost lightgbm matplotlib nfl_data_py
```

### Run the App
```bash
streamlit run chatbot.py
```

### Train Models (Optional)
```bash
jupyter notebook nfl_deep_learning_due.ipynb
```

## 📁 Project Files

- `chatbot.py` - Streamlit web interface - Not needed unless you want to use the streamlit interface
- `nfl_deep_learning_due.ipynb` - Model training notebook
- `nfl_2025_complete_schedule.py` - 2025 NFL schedule
- `nfl_injuries_20251118.csv` - Injury data
- `nfl_dl_model.pth` - Trained model weights

## 📊 Getting NFL Data

The NFL data files are too large for GitHub. To get them:

1. Run the Jupyter notebook: `nfl_deep_learning_due.ipynb`
2. The notebook automatically downloads all necessary data via `nfl_data_py`
3. Data saves to `nfl_data/` folder

## 🏗️ Model Architecture

**Deep Learning Network:**
```
Input → 96 neurons (BatchNorm + ReLU + Dropout 40%)
      → 48 neurons (BatchNorm + ReLU + Dropout 40%)
      → Output (Sigmoid)
```

**Training Data:**
- NFL seasons 1999-2024 (~7,200 games)
- Features: Passing/rushing yards, turnovers, home advantage, injury impact, etc.

## 👤 Author

**Jaylon Taylor**  
ISAT 449 Deep Learning - James Madison University  
GitHub: [@jaylont](https://github.com/jaylont)

## 📝 License

MIT License

## 🙏 Credits

- Data: [nfl_data_py](https://github.com/cooperdff/nfl_data_py)
- Frameworks: PyTorch, Streamlit, scikit-learn

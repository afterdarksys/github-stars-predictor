import numpy as np
from sklearn.ensemble import RandomForestRegressor
import random

class StarsPredictor:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=50, random_state=42)
        self._train_dummy_model()
        
    def _train_dummy_model(self):
        """Train a dummy model on synthetic data to act as a baseline."""
        np.random.seed(42)
        X = []
        y = []
        for _ in range(1000):
            # Features:
            # 0: name length (1-50)
            # 1: description length (0-1000)
            # 2: has_readme (0 or 1)
            # 3: number of topics (0-10)
            name_len = np.random.randint(1, 50)
            desc_len = np.random.randint(0, 1000)
            has_readme = np.random.randint(0, 2)
            topics = np.random.randint(0, 10)
            
            # Synthetic rules for stars:
            # - More description = slightly more stars
            # - Having a README is a big boost
            # - More topics = more discoverability
            base_stars = np.random.randint(0, 100)
            stars = base_stars + (desc_len * 0.1) + (has_readme * 200) + (topics * 30)
            
            X.append([name_len, desc_len, has_readme, topics])
            y.append(stars)
            
        self.model.fit(X, y)
        
    def predict_baseline(self, repo_data: dict) -> float:
        """Predict baseline stars based on simple metadata."""
        name_len = len(repo_data.get("name", ""))
        desc_len = len(repo_data.get("description", ""))
        has_readme = 1 if repo_data.get("has_readme", True) else 0
        topics = len(repo_data.get("topics", []))
        
        X_test = np.array([[name_len, desc_len, has_readme, topics]])
        return self.model.predict(X_test)[0]

predictor_instance = StarsPredictor()

def get_baseline_prediction(repo_data: dict) -> float:
    return predictor_instance.predict_baseline(repo_data)

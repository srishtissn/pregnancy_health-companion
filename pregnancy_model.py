# model/pregnancy_model.py  (scikit-learn loader)
import os
import numpy as np
from joblib import load

class PregnancyModel:
    def __init__(self, model_path="model/saved_model/pregnancy_model.joblib"):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}. Run model/train_model.py first.")
        data = load(model_path)
        self.pipeline = data["pipeline"]
        self.features = data["feature_order"]
        self.label_map = data.get("label_map", {0:"Low Risk",1:"Medium Risk",2:"High Risk"})

    def _prepare_input(self, input_dict):
        inp = {}
        for f in self.features:
            found = None
            for k in input_dict:
                if k.lower() == f.lower():
                    found = k
                    break
            if found is None:
                raise ValueError(f"Missing required feature '{f}' in input data")
            try:
                val = float(input_dict[found])
            except:
                raise ValueError(f"Feature '{f}' must be numeric; got {input_dict[found]}")
            inp[f] = val
        arr = np.array([inp[f] for f in self.features]).reshape(1, -1)
        return arr

    def predict(self, data):
        X = self._prepare_input(data)
        probs = self.pipeline.predict_proba(X)[0]
        pred_class = int(self.pipeline.predict(X)[0])
        pred_prob = float(probs[pred_class])
        label = self.label_map.get(pred_class, str(pred_class))
        return pred_prob, label, pred_class

    def predict_probs(self, data):
        X = self._prepare_input(data)
        probs = self.pipeline.predict_proba(X)[0]
        return [float(p) for p in probs]

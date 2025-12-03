import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
import xgboost as xgb


class SentinelPredictor:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.encoders = {}
        self.feature_columns = []
        self.original_columns = []
    
    def preprocess(self, df):
        """Clean and prepare data for prediction"""
        df = df.copy()
        
        # Store original columns
        self.original_columns = df.columns.tolist()
        
        # Handle missing values - fixed for pandas 3.0
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].fillna('Unknown')
            else:
                df[col] = df[col].fillna(df[col].median())
        
        # Encode categorical columns
        for col in df.select_dtypes(include=['object']).columns:
            if col not in self.encoders:
                self.encoders[col] = LabelEncoder()
                df[col] = self.encoders[col].fit_transform(df[col].astype(str))
            else:
                # Handle unseen labels
                le = self.encoders[col]
                df[col] = df[col].astype(str).apply(
                    lambda x: le.transform([x])[0] if x in le.classes_ else -1
                )
        
        return df
    
    def train(self, df, target_column):
        """Train the prediction model"""
        df_processed = self.preprocess(df)
        
        X = df_processed.drop(columns=[target_column])
        y = df_processed[target_column]
        
        self.feature_columns = X.columns.tolist()
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42
        )
        
        # Train XGBoost model
        self.model = xgb.XGBClassifier(
            n_estimators=100,
            max_depth=5,
            learning_rate=0.1,
            random_state=42,
            eval_metric='logloss'
        )
        self.model.fit(X_train, y_train)
        
        # Return accuracy
        accuracy = self.model.score(X_test, y_test)
        return accuracy
    
    def predict(self, df):
        """Make predictions on new data"""
        original_df = df.copy()
        df_processed = self.preprocess(df)
        
        # Ensure same columns as training
        for col in self.feature_columns:
            if col not in df_processed.columns:
                df_processed[col] = 0
        
        # Only keep feature columns
        df_processed = df_processed[[col for col in self.feature_columns if col in df_processed.columns]]
        
        # Scale and predict
        X_scaled = self.scaler.transform(df_processed)
        predictions = self.model.predict(X_scaled)
        probabilities = self.model.predict_proba(X_scaled)
        
        # Get risk percentage (probability of churn/burnout)
        risk_scores = probabilities[:, 1] * 100
        
        # Add results to original dataframe
        original_df['risk_score'] = risk_scores.round(1)
        original_df['risk_level'] = pd.cut(
            risk_scores,
            bins=[-1, 40, 70, 100],
            labels=['Low', 'Medium', 'High']
        )
        original_df['prediction'] = predictions
        
        return original_df
    
    def get_feature_importance(self):
        """Get which features matter most for predictions"""
        if self.model is None:
            return None
        
        importance = pd.DataFrame({
            'feature': self.feature_columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        return importance
    
    def explain_prediction(self, row_data):
        """Explain why a specific prediction was made"""
        if self.model is None:
            return "Model not trained yet"
        
        importance = self.get_feature_importance()
        top_features = importance.head(5)['feature'].tolist()
        
        explanations = []
        for feature in top_features:
            if feature in row_data:
                explanations.append(f"{feature}: {row_data[feature]}")
        
        return explanations


class CustomerChurnPredictor(SentinelPredictor):
    """Specialized predictor for customer churn"""
    
    def __init__(self):
        super().__init__()
        self.recommended_actions = {
            'High': [
                "Send personalized discount (20% off)",
                "Trigger urgent call from account manager",
                "Send 'We miss you' email campaign"
            ],
            'Medium': [
                "Send loyalty reward notification",
                "Invite to exclusive webinar/event",
                "Share new feature announcements"
            ],
            'Low': [
                "Continue regular engagement",
                "Send satisfaction survey",
                "Offer referral program"
            ]
        }
    
    def get_actions(self, risk_level):
        return self.recommended_actions.get(risk_level, [])


class EmployeeBurnoutPredictor(SentinelPredictor):
    """Specialized predictor for employee burnout"""
    
    def __init__(self):
        super().__init__()
        self.recommended_actions = {
            'High': [
                "Schedule immediate 1:1 with manager",
                "Review and reduce workload",
                "Offer mental health resources",
                "Consider temporary project reassignment"
            ],
            'Medium': [
                "Check in via casual conversation",
                "Review upcoming deadlines",
                "Encourage PTO usage",
                "Offer flexible work arrangements"
            ],
            'Low': [
                "Continue regular check-ins",
                "Recognize good work publicly",
                "Discuss career growth opportunities"
            ]
        }
    
    def get_actions(self, risk_level):
        return self.recommended_actions.get(risk_level, [])
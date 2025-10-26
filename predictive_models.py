"""
Predictive Models Module
Implements ensemble of ML models for stock price prediction
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping
import logging
from typing import Dict, Tuple, List
import joblib

logger = logging.getLogger(__name__)


class PredictiveModels:
    """Ensemble of predictive models for stock price forecasting"""
    
    def __init__(self, config: dict = None):
        """
        Initialize predictive models
        
        Args:
            config: Configuration dictionary for models
        """
        self.config = config or {}
        self.models = {}
        self.scalers = {}
        self.is_trained = False
        self.performance_metrics = {}
        
    def initialize_models(self):
        """Initialize all models"""
        # Random Forest
        rf_config = self.config.get('random_forest', {})
        self.models['random_forest'] = RandomForestRegressor(
            n_estimators=rf_config.get('n_estimators', 100),
            max_depth=rf_config.get('max_depth', 10),
            random_state=rf_config.get('random_state', 42),
            n_jobs=-1
        )
        
        # Gradient Boosting
        gb_config = self.config.get('gradient_boosting', {})
        self.models['gradient_boosting'] = GradientBoostingRegressor(
            n_estimators=gb_config.get('n_estimators', 100),
            learning_rate=gb_config.get('learning_rate', 0.1),
            max_depth=gb_config.get('max_depth', 5),
            random_state=gb_config.get('random_state', 42)
        )
        
        # Support Vector Regression
        svr_config = self.config.get('svr', {})
        self.models['svr'] = SVR(
            kernel=svr_config.get('kernel', 'rbf'),
            C=svr_config.get('C', 100),
            gamma=svr_config.get('gamma', 0.1),
            epsilon=svr_config.get('epsilon', 0.1)
        )
        
        # Initialize scalers for each model
        for model_name in self.models.keys():
            self.scalers[model_name] = StandardScaler()
        
        # LSTM will be initialized separately due to different architecture
        self.scalers['lstm'] = StandardScaler()
        
        logger.info("Models initialized successfully")
    
    def train(self, X_train: pd.DataFrame, y_train: pd.Series, 
              X_test: pd.DataFrame, y_test: pd.Series):
        """
        Train all models
        
        Args:
            X_train: Training features
            y_train: Training target
            X_test: Test features
            y_test: Test target
        """
        if not self.models:
            self.initialize_models()
        
        logger.info("Starting model training...")
        
        # Train traditional ML models
        for model_name, model in self.models.items():
            logger.info(f"Training {model_name}...")
            
            # Scale features
            X_train_scaled = self.scalers[model_name].fit_transform(X_train)
            X_test_scaled = self.scalers[model_name].transform(X_test)
            
            # Train model
            model.fit(X_train_scaled, y_train)
            
            # Evaluate
            train_pred = model.predict(X_train_scaled)
            test_pred = model.predict(X_test_scaled)
            
            self.performance_metrics[model_name] = {
                'train_mae': mean_absolute_error(y_train, train_pred),
                'test_mae': mean_absolute_error(y_test, test_pred),
                'train_rmse': np.sqrt(mean_squared_error(y_train, train_pred)),
                'test_rmse': np.sqrt(mean_squared_error(y_test, test_pred)),
                'train_r2': r2_score(y_train, train_pred),
                'test_r2': r2_score(y_test, test_pred),
                'train_mape': self._calculate_mape(y_train, train_pred),
                'test_mape': self._calculate_mape(y_test, test_pred)
            }
            
            logger.info(f"{model_name} - Test MAE: {self.performance_metrics[model_name]['test_mae']:.4f}, "
                       f"Test R²: {self.performance_metrics[model_name]['test_r2']:.4f}")
        
        # Train LSTM
        self._train_lstm(X_train, y_train, X_test, y_test)
        
        self.is_trained = True
        logger.info("All models trained successfully")
    
    def _train_lstm(self, X_train: pd.DataFrame, y_train: pd.Series,
                    X_test: pd.DataFrame, y_test: pd.Series):
        """Train LSTM model"""
        logger.info("Training LSTM model...")
        
        lstm_config = self.config.get('lstm', {})
        lookback = lstm_config.get('lookback', 60)
        
        # Prepare data for LSTM
        X_train_lstm, y_train_lstm = self._prepare_lstm_data(X_train, y_train, lookback)
        X_test_lstm, y_test_lstm = self._prepare_lstm_data(X_test, y_test, lookback)
        
        if len(X_train_lstm) == 0 or len(X_test_lstm) == 0:
            logger.warning("Insufficient data for LSTM training")
            return
        
        # Scale data
        n_samples_train, n_timesteps, n_features = X_train_lstm.shape
        X_train_reshaped = X_train_lstm.reshape(-1, n_features)
        X_train_scaled = self.scalers['lstm'].fit_transform(X_train_reshaped)
        X_train_scaled = X_train_scaled.reshape(n_samples_train, n_timesteps, n_features)
        
        n_samples_test = X_test_lstm.shape[0]
        X_test_reshaped = X_test_lstm.reshape(-1, n_features)
        X_test_scaled = self.scalers['lstm'].transform(X_test_reshaped)
        X_test_scaled = X_test_scaled.reshape(n_samples_test, n_timesteps, n_features)
        
        # Build LSTM model
        model = Sequential([
            LSTM(units=lstm_config.get('units', 50), 
                 return_sequences=True, 
                 input_shape=(n_timesteps, n_features)),
            Dropout(lstm_config.get('dropout', 0.2)),
            LSTM(units=lstm_config.get('units', 50), return_sequences=False),
            Dropout(lstm_config.get('dropout', 0.2)),
            Dense(units=25),
            Dense(units=1)
        ])
        
        model.compile(optimizer='adam', loss='mean_squared_error')
        
        # Early stopping
        early_stop = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
        
        # Train
        model.fit(
            X_train_scaled, y_train_lstm,
            epochs=lstm_config.get('epochs', 50),
            batch_size=lstm_config.get('batch_size', 32),
            validation_split=0.1,
            callbacks=[early_stop],
            verbose=0
        )
        
        self.models['lstm'] = model
        
        # Evaluate
        train_pred = model.predict(X_train_scaled, verbose=0).flatten()
        test_pred = model.predict(X_test_scaled, verbose=0).flatten()
        
        self.performance_metrics['lstm'] = {
            'train_mae': mean_absolute_error(y_train_lstm, train_pred),
            'test_mae': mean_absolute_error(y_test_lstm, test_pred),
            'train_rmse': np.sqrt(mean_squared_error(y_train_lstm, train_pred)),
            'test_rmse': np.sqrt(mean_squared_error(y_test_lstm, test_pred)),
            'train_r2': r2_score(y_train_lstm, train_pred),
            'test_r2': r2_score(y_test_lstm, test_pred),
            'train_mape': self._calculate_mape(y_train_lstm, train_pred),
            'test_mape': self._calculate_mape(y_test_lstm, test_pred)
        }
        
        logger.info(f"LSTM - Test MAE: {self.performance_metrics['lstm']['test_mae']:.4f}, "
                   f"Test R²: {self.performance_metrics['lstm']['test_r2']:.4f}")
    
    def _prepare_lstm_data(self, X: pd.DataFrame, y: pd.Series, 
                           lookback: int) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare data for LSTM (create sequences)"""
        X_lstm = []
        y_lstm = []
        
        X_array = X.values
        y_array = y.values
        
        for i in range(lookback, len(X_array)):
            X_lstm.append(X_array[i-lookback:i])
            y_lstm.append(y_array[i])
        
        return np.array(X_lstm), np.array(y_lstm)
    
    def predict(self, X: pd.DataFrame, days_ahead: int = 1) -> Dict[str, np.ndarray]:
        """
        Make predictions using all models
        
        Args:
            X: Features for prediction
            days_ahead: Number of days to predict ahead
            
        Returns:
            Dictionary with predictions from each model
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before prediction")
        
        predictions = {}
        
        # Traditional ML models
        for model_name in ['random_forest', 'gradient_boosting', 'svr']:
            X_scaled = self.scalers[model_name].transform(X)
            predictions[model_name] = self.models[model_name].predict(X_scaled)
        
        # LSTM prediction
        if 'lstm' in self.models:
            try:
                lstm_config = self.config.get('lstm', {})
                lookback = lstm_config.get('lookback', 60)
                
                if len(X) >= lookback:
                    X_lstm = X.values[-lookback:].reshape(1, lookback, X.shape[1])
                    X_lstm_scaled = self.scalers['lstm'].transform(
                        X_lstm.reshape(-1, X.shape[1])
                    ).reshape(1, lookback, X.shape[1])
                    predictions['lstm'] = self.models['lstm'].predict(X_lstm_scaled, verbose=0).flatten()
                else:
                    logger.warning("Insufficient data for LSTM prediction")
            except Exception as e:
                logger.error(f"LSTM prediction error: {str(e)}")
        
        return predictions
    
    def get_ensemble_prediction(self, predictions: Dict[str, np.ndarray]) -> float:
        """
        Get ensemble prediction (weighted average)
        
        Args:
            predictions: Dictionary of predictions from each model
            
        Returns:
            Ensemble prediction value
        """
        # Weight by model performance (inverse of test MAE)
        weights = {}
        total_weight = 0
        
        for model_name, pred in predictions.items():
            if model_name in self.performance_metrics:
                mae = self.performance_metrics[model_name]['test_mae']
                weight = 1 / (mae + 1e-6)  # Avoid division by zero
                weights[model_name] = weight
                total_weight += weight
        
        # Normalize weights
        for model_name in weights:
            weights[model_name] /= total_weight
        
        # Calculate weighted average
        ensemble_pred = 0
        for model_name, pred in predictions.items():
            if model_name in weights:
                ensemble_pred += weights[model_name] * pred[-1]
        
        return ensemble_pred
    
    def get_prediction_confidence(self, predictions: Dict[str, np.ndarray]) -> float:
        """
        Calculate prediction confidence based on model agreement
        
        Args:
            predictions: Dictionary of predictions from each model
            
        Returns:
            Confidence score (0-1)
        """
        pred_values = [pred[-1] for pred in predictions.values()]
        
        # Calculate coefficient of variation
        mean_pred = np.mean(pred_values)
        std_pred = np.std(pred_values)
        
        if mean_pred == 0:
            return 0.5
        
        cv = std_pred / abs(mean_pred)
        
        # Convert to confidence (lower CV = higher confidence)
        confidence = 1 / (1 + cv)
        
        return confidence
    
    def _calculate_mape(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Mean Absolute Percentage Error"""
        mask = y_true != 0
        return np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100
    
    def get_performance_summary(self) -> pd.DataFrame:
        """Get performance metrics summary as DataFrame"""
        return pd.DataFrame(self.performance_metrics).T

"""
Test script to verify model training works without NaN errors
"""

from data_collector import DataCollector
from technical_indicators import TechnicalIndicators
from predictive_models import PredictiveModels
from config import MODEL_CONFIG

def test_model_training(symbol='AAPL', period='6mo'):
    """Test complete workflow including model training"""
    try:
        print(f"Testing model training for {symbol}...")
        print("="*60)
        
        # Step 1: Load data
        print("\n1. Loading data...")
        collector = DataCollector(symbol, period)
        df = collector.fetch_data()
        df = collector.preprocess_data()
        print(f"   [OK] Loaded {len(df)} rows")
        
        # Step 2: Add technical indicators
        print("\n2. Adding technical indicators...")
        df = TechnicalIndicators.calculate_all(df)
        print(f"   [OK] Added indicators, {len(df.columns)} columns")
        
        # Step 3: Prepare features
        print("\n3. Preparing features...")
        X, y = collector.prepare_features(df)
        print(f"   [OK] Features: {len(X)} samples, {len(X.columns)} features")
        
        # Check for NaN
        nan_count = X.isna().sum().sum()
        print(f"   [CHECK] NaN values in X: {nan_count}")
        if nan_count > 0:
            print(f"   [WARNING] Found {nan_count} NaN values!")
            print("   Columns with NaN:")
            nan_cols = X.columns[X.isna().any()].tolist()
            for col in nan_cols:
                print(f"      - {col}: {X[col].isna().sum()} NaN values")
            return False
        else:
            print("   [OK] No NaN values found!")
        
        # Step 4: Split data
        print("\n4. Splitting data...")
        X_train, X_test, y_train, y_test = collector.split_data(X, y, train_size=0.8)
        print(f"   [OK] Train: {len(X_train)}, Test: {len(X_test)}")
        
        # Step 5: Train models (with reduced epochs for testing)
        print("\n5. Training models (this may take a minute)...")
        config = MODEL_CONFIG.copy()
        config['lstm']['epochs'] = 10  # Reduced for testing
        
        models = PredictiveModels(config=config)
        models.train(X_train, y_train, X_test, y_test)
        print("   [OK] Models trained successfully!")
        
        # Step 6: Check performance
        print("\n6. Model Performance:")
        perf = models.get_performance_summary()
        for model_name in perf.index:
            mae = perf.loc[model_name, 'test_mae']
            r2 = perf.loc[model_name, 'test_r2']
            print(f"   {model_name:20s} - MAE: {mae:.4f}, R2: {r2:.4f}")
        
        print("\n" + "="*60)
        print("[SUCCESS] Model training completed without errors!")
        print("="*60)
        return True
        
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("\n" + "="*60)
    print("MODEL TRAINING TEST")
    print("="*60)
    
    success = test_model_training('AAPL', '6mo')
    
    print("\n" + "="*60)
    if success:
        print("TEST RESULT: PASSED")
    else:
        print("TEST RESULT: FAILED")
    print("="*60)

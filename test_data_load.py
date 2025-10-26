"""
Test script to verify data loading works
"""

from data_collector import DataCollector
from technical_indicators import TechnicalIndicators

def test_load_data(symbol='AAPL', period='1mo'):
    """Test loading and processing data"""
    try:
        print(f"Testing data load for {symbol}...")
        
        # Step 1: Create collector
        print("1. Creating DataCollector...")
        collector = DataCollector(symbol, period)
        
        # Step 2: Fetch data
        print("2. Fetching data...")
        df = collector.fetch_data()
        print(f"   [OK] Fetched {len(df)} rows")
        
        # Step 3: Preprocess
        print("3. Preprocessing data...")
        df = collector.preprocess_data()
        print(f"   [OK] Preprocessed to {len(df)} rows")
        
        # Step 4: Add technical indicators
        print("4. Adding technical indicators...")
        df = TechnicalIndicators.calculate_all(df)
        print(f"   [OK] Added indicators, now {len(df.columns)} columns")
        
        print(f"\n[SUCCESS] Data loaded for {symbol}")
        print(f"   Rows: {len(df)}")
        print(f"   Columns: {len(df.columns)}")
        print(f"   Date range: {df.index[0]} to {df.index[-1]}")
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("="*60)
    print("DATA LOAD TEST")
    print("="*60)
    print()
    
    # Test US stock
    success1 = test_load_data('AAPL', '1mo')
    print()
    
    # Test Indian stock
    print("-"*60)
    success2 = test_load_data('TCS.NS', '1mo')
    print()
    
    print("="*60)
    if success1 and success2:
        print("[SUCCESS] ALL TESTS PASSED!")
    else:
        print("[FAILED] SOME TESTS FAILED")
    print("="*60)

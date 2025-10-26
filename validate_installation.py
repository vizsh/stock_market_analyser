"""
Installation Validation Script
Checks if all required packages are installed correctly
"""

import sys

def check_package(package_name, import_name=None):
    """Check if a package can be imported"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"✓ {package_name:20s} - OK")
        return True
    except ImportError as e:
        print(f"✗ {package_name:20s} - FAILED: {str(e)}")
        return False

def main():
    print("="*60)
    print("INSTALLATION VALIDATION")
    print("="*60)
    print()
    
    packages = [
        ("pandas", "pandas"),
        ("numpy", "numpy"),
        ("yfinance", "yfinance"),
        ("scikit-learn", "sklearn"),
        ("tensorflow", "tensorflow"),
        ("keras", "keras"),
        ("ta", "ta"),
        ("textblob", "textblob"),
        ("requests", "requests"),
        ("beautifulsoup4", "bs4"),
        ("plotly", "plotly"),
        ("matplotlib", "matplotlib"),
        ("seaborn", "seaborn"),
        ("streamlit", "streamlit"),
        ("pytest", "pytest"),
        ("joblib", "joblib"),
    ]
    
    print("Checking required packages:")
    print()
    
    results = []
    for package_name, import_name in packages:
        results.append(check_package(package_name, import_name))
    
    print()
    print("="*60)
    
    success_count = sum(results)
    total_count = len(results)
    
    if success_count == total_count:
        print(f"✓ ALL PACKAGES INSTALLED ({success_count}/{total_count})")
        print("="*60)
        print()
        print("Installation successful! You can now run:")
        print("  streamlit run app.py")
        print()
        return 0
    else:
        print(f"✗ SOME PACKAGES MISSING ({success_count}/{total_count})")
        print("="*60)
        print()
        print("Please run: pip install -r requirements.txt")
        print()
        return 1

if __name__ == "__main__":
    sys.exit(main())

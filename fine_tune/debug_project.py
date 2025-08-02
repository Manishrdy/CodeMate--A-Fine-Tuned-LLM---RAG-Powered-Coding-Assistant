# Debug script to check project structure
import os
import sys

# Get the root directory
current_dir = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(current_dir)

print(f"Root directory: {ROOT_DIR}")
print(f"Contents of root directory:")
try:
    for item in os.listdir(ROOT_DIR):
        item_path = os.path.join(ROOT_DIR, item)
        if os.path.isdir(item_path):
            print(f"  📁 {item}/")
        else:
            print(f"  📄 {item}")
except Exception as e:
    print(f"Error listing root directory: {e}")

# Check if backend directory exists
backend_path = os.path.join(ROOT_DIR, "backend")
print(f"\nChecking backend directory: {backend_path}")
print(f"Backend directory exists: {os.path.exists(backend_path)}")

if os.path.exists(backend_path):
    print(f"Contents of backend directory:")
    try:
        for item in os.listdir(backend_path):
            print(f"  📄 {item}")
    except Exception as e:
        print(f"Error listing backend directory: {e}")
    
    # Check logger.py specifically
    logger_path = os.path.join(backend_path, "logger.py")
    print(f"\nLogger file path: {logger_path}")
    print(f"Logger file exists: {os.path.exists(logger_path)}")
    
    if os.path.exists(logger_path):
        print("Logger file contents (first 10 lines):")
        try:
            with open(logger_path, 'r') as f:
                lines = f.readlines()[:10]
                for i, line in enumerate(lines, 1):
                    print(f"  {i:2d}: {line.rstrip()}")
        except Exception as e:
            print(f"Error reading logger file: {e}")

# Check if we can import backend as a module
sys.path.insert(0, ROOT_DIR)
print(f"\nTrying to import backend...")
try:
    import backend
    print(f"✅ Successfully imported backend")
    print(f"Backend module path: {backend.__file__ if hasattr(backend, '__file__') else 'No __file__ attribute'}")
except Exception as e:
    print(f"❌ Failed to import backend: {e}")

# Check if backend has logger
try:
    from backend import logger
    print(f"✅ Successfully imported logger from backend")
except Exception as e:
    print(f"❌ Failed to import logger from backend: {e}")

# Check Python path and modules
print(f"\nPython path entries:")
for i, path in enumerate(sys.path[:5]):
    print(f"  {i}: {path}")
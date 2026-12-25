import os
os.environ['PYTHONPATH'] = os.path.dirname(os.path.abspath(__file__))
print("Path of the current script:", os.getenv('PYTHONPATH'))

for item in os.listdir("."):
    print(item)
import pickle

# Original Python object
data = {"name": "Alice", "age": 25, "skills": ["Python", "SQL"]}

# Pickling → save to file
with open("data.pkl" ,"wb") as f:
    pickle.dump(data ,f)

# Unpickling → load from file
with open("data.pkl", "rb") as f:
    loaded_data = pickle.load(f)

print(loaded_data)
# Output: {'name': 'Alice', 'age': 25, 'skills': ['Python', 'SQL']}
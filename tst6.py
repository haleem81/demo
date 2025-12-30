data = [
    {
        "id": 1,
        "name": "Alice",
        "skills": ["Python", "SQL", "AWS"],
        "projects": [
            {"name": "Data Lake", "duration": 6},
            {"name": "ETL Pipeline", "duration": 4}
        ]
    },
    {
        "id": 2,
        "name": "Bob",
        "skills": ["Java", "Spark"],
        "projects": [
            {"name": "Streaming", "duration": 3}
        ]
    }
]
import pandas as pd

df = pd.DataFrame(data)
print(df)
df_exploded = df.explode("skills", ignore_index=True)
print(df_exploded)

print("--------------------------------------------------------------------------------------------")
df_exploded = df_exploded.explode("projects", ignore_index=True)
print(df_exploded)
print("--------------------------------------------------------------------------------------------")
projects_df = pd.json_normalize(df_exploded["projects"]).add_prefix("project_")

print(projects_df)
final_df = df_exploded.drop(columns=["projects"]).join(projects_df)
print(final_df)


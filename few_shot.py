import json
import os   
import pandas as pd


class FewShotPosts:
    def __init__(self, file_path):
        self.df = None
        self.unique_tags = None
        self.load_posts(file_path=r"C:\Users\diyap\OneDrive\Desktop\ProjectsVsCode\Linkedin-post-Generator\data\processed_posts.json")
        
    def load_posts(self, file_path):
        with open(file_path, encoding="utf-8") as f:
            posts = json.load(f)
            self.df =  pd.json_normalize(posts) 
            # pd.json_normalize() is a function within the pandas library designed to flatten semi-structured JSON data into a flat table, 
            # also known as a DataFrame. This function is particularly useful when dealing with nested JSON structures, common in data retrieved from APIs 
            # or NoSQL databases, and transforming them into a more manageable tabular format for analysis.
            self.df["lenght"] = self.df["line_count"].apply(self.categorize_length)
            all_tags = self.df["tags"].apply(lambda x: x).sum()# sum will help add all the tags in a single list
            self.unique_tags = set(list(all_tags))# we remove duplicates from all using set

    def categorize_length(self, line_count):
        if line_count < 6:
            return "Short"
        elif 6 <= line_count <= 13:
            return "Medium"
        else:
            return "Long"
        
    def get_tags(self):
        return self.unique_tags

    def get_filtered_posts(self, length, language, tag):
        df_filtered = self.df[
            (self.df["lenght"] == length) & 
            (self.df["language"] == language) & 
            (self.df["tags"].apply(lambda x: tag in x))
        ]
        return df_filtered.to_dict(orient="records")


if __name__ == "__main__":
    fs = FewShotPosts(r"C:\Users\diyap\OneDrive\Desktop\ProjectsVsCode\Linkedin-post-Generator\data\processed_posts.json")
    posts = fs.get_filtered_posts("Short", "English", "Job Search")
    print(posts)
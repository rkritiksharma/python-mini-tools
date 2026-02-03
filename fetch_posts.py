import requests


def fetch_posts(url):
    response=requests.get(url)
    if response.status_code==200:
        return response.json()
    return []



def clean_posts(posts):
    cleaned=[]
    for post in posts:
        cleaned.append({
            "id":post["id"],
            "title":post["title"],
            "userId":post["userId"]
        })
        return cleaned
    


import json

def save_json(data,filename):
    with open(filename,"w") as f:
        json.dump(data,f,indent=2)

API_URL = "https://jsonplaceholder.typicode.com/posts"

posts = fetch_posts(API_URL)
cleaned_posts = clean_posts(posts)
save_json(cleaned_posts, "posts.json")

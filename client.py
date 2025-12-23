import requests
import json
from cache import save_to_cache , get_from_cache , update_cache
from decorators import retry , rate_limit_handler


@rate_limit_handler
@retry
def get_user(username):
    key = f"user:{username}"
    cache_key = f"https://api.github.com/users/{username}"
    cache = get_from_cache(key)
    if cache is not None and cache != "old":
        return cache
    response = requests.get(cache_key)
    if response.status_code == 404:
        return None
    if response.status_code == 200:
         response = response.json()
         user_data = {    "login": response["login"],            "name": response["name"],           "public_repos": response["public_repos"],\
                          "followers": response["followers"],    "following": response["following"]}
         if cache == "old":
             update_cache(key , user_data)
             return get_from_cache(key)
         save_to_cache(key , user_data)
         return user_data


@rate_limit_handler
@retry
def get_repos(username):
    key = f"repos:{username}"
    cache_key = f"https://api.github.com/users/{username}/repos"
    cache = get_from_cache(key)
    if cache is not None and cache != "old":
        return cache
    response = requests.get(cache_key)
    if response.status_code == 404:
        return None
    if response.status_code == 200:
        response = response.json()
        sorted_response = sorted(response , key=lambda x: x["stargazers_count"] , reverse= True)
        top_5 = []
        for repo in sorted_response[:5]:  # Take only first 5
            top_5.append({
        "name": repo["name"],
        "stars": repo["stargazers_count"],
        "description": repo["description"]
    })
        if cache == "old":
            update_cache(key, top_5)
            return get_from_cache(key)
        
        save_to_cache(key , top_5)
        return top_5

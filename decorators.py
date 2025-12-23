import requests



def retry(func):
    def wrapper(*args , **kwargs):
        attempt = 3
        for i in range(attempt):
            try:
                return func(*args , **kwargs)
            except requests.ConnectionError:
                wait = 2**i
                print(f"Connection failed. Trying again, wait {wait} seconds ...")
                if i == attempt -1:
                    return f"After {attempt} try, could not connect. Try later!"    
    return wrapper



def rate_limit_handler(func):
    def wrapper(*args , **kwargs):
        response = func(*args , **kwargs)
        if hasattr(response, 'status_code') and response.status_code == 403:
            return None
        
        return response
    return wrapper


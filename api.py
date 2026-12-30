import requests
class Api:
    
    def api_request(self,url):
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
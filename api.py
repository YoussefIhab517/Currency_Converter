import requests
class Api:
    
    def api_request(self,url):
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    
    def request_rate(self,src,dest):
        url = f"https://api.frankfurter.dev/v2/rate/{src}/{dest}"
        return self.api_request(url)['rate']
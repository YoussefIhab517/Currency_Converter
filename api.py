import requests
class Api:
    
    def api_request(self,url):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException:
            return "api Error"
        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            return "api Error"
        if type(data) != dict:
            return "api Error"
        return data
    
    def request_rate(self,src,dest):
        url = f"https://api.frankfurter.dev/v2/rate/{src}/{dest}"
        data_response = self.api_request(url)
        if data_response == 'api Error':
            return None
        try:
            rate = data_response['rate']
        except KeyError:
            return None
        try:
            rate = float(rate)
        except (ValueError, TypeError):
            return None
        return rate
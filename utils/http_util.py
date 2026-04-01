import requests




class HTTPClient:
    def __init__(self,base_url):
        self.base_url = base_url
        self.session = requests.Session()
        
    def post(self, path, data=None, json=None, headers=None):
        url = self.base_url + path
        return self.session.post(url, data=data, json=json, headers=headers)
    
    def get(self, path, params=None, headers=None):
        url = self.base_url + path
        return self.session.get(url, params=params, headers=headers)
    
    def put(self, path, data=None, json=None, headers=None):
        url = self.base_url + path
        return self.session.put(url, data=data, json=json, headers=headers)
    
    def delete(self, path, headers=None):
        url = self.base_url + path
        return self.session.delete(url, headers=headers)
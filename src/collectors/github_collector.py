
from .base_collector import BaseCollector
class GitHubCollector(BaseCollector):
    def collect(self,target):
        #Call Github
        return{"repo":"example","owner":target}
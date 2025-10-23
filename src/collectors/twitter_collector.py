
from .base_collector import BaseCollector
class TwitterCollector(BaseCollector):
    def collect(self,target):
        #Call Twitter
        return{"repo":"example","owner":target}
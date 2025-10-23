from .github_collector import GitHubCollector
from .twitter_collector import TwitterCollector

class CollectorFactory:
    @staticmethod
    def create_collector(name):
        if name == "github":
            return GitHubCollector()        
        # Add more collectors as needed
        elif name == "twitter":
            return TwitterCollector()
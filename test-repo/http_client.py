"""
HTTP client with retry logic and exponential backoff
"""
import time
import logging
from typing import Optional, Dict, Any
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

logger = logging.getLogger(__name__)


class RetryHTTPClient:
    """HTTP client with configurable retry logic"""
    
    def __init__(
        self,
        max_retries: int = 3,
        backoff_factor: float = 0.5,
        status_forcelist: tuple = (500, 502, 503, 504),
        timeout: int = 30
    ):
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.status_forcelist = status_forcelist
        self.timeout = timeout
        
        # Create session with retry strategy
        self.session = self._create_session()
    
    def _create_session(self) -> requests.Session:
        """Create a requests session with retry configuration"""
        session = requests.Session()
        
        # Configure retry strategy
        retry_strategy = Retry(
            total=self.max_retries,
            backoff_factor=self.backoff_factor,
            status_forcelist=self.status_forcelist,
            method_whitelist=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE", "POST"]
        )
        
        # Mount adapter with retry strategy
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
    
    def get(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """
        Send GET request with retry logic
        
        Args:
            url: Target URL
            headers: Optional request headers
            params: Optional query parameters
            
        Returns:
            Response object
            
        Raises:
            requests.RequestException: If all retries fail
        """
        try:
            logger.info(f"GET request to {url}")
            response = self.session.get(
                url,
                headers=headers,
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response
        
        except requests.exceptions.Timeout:
            logger.error(f"Request to {url} timed out after {self.timeout}s")
            raise
        
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error for {url}: {e}")
            raise
        
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP error for {url}: {e}")
            raise
    
    def post(
        self,
        url: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """
        Send POST request with retry logic
        
        Args:
            url: Target URL
            data: Form data to send
            json: JSON data to send
            headers: Optional request headers
            
        Returns:
            Response object
            
        Raises:
            requests.RequestException: If all retries fail
        """
        try:
            logger.info(f"POST request to {url}")
            response = self.session.post(
                url,
                data=data,
                json=json,
                headers=headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response
        
        except requests.exceptions.RequestException as e:
            logger.error(f"POST request failed for {url}: {e}")
            raise
    
    def close(self):
        """Close the session"""
        self.session.close()
        logger.info("HTTP session closed")


# Example usage
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Create client with custom settings
    client = RetryHTTPClient(
        max_retries=5,
        backoff_factor=1.0,
        timeout=60
    )
    
    try:
        # Make request
        response = client.get("https://api.example.com/data")
        print(f"Status: {response.status_code}")
        print(f"Data: {response.json()}")
    
    finally:
        client.close()

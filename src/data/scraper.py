# -*- coding: utf-8 -*-
import requests
from bs4 import BeautifulSoup

class APIDocsScraper:
    def __init__(self, api_url="https://core.telegram.org/bots/api"):
        self.api_url = api_url
    
    def scrape_documentation(self):
        """Scrape documentation from Telegram Bot API official website"""
        response = requests.get(self.api_url)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        content_sections = soup.find_all(['h2', 'h3', 'h4', 'p', 'code'])
        processed_content = []
        
        for element in content_sections:
            if element.name in ['h2', 'h3', 'h4']:
                processed_content.append(f"## {element.get_text().strip()}")
            elif element.name == 'p':
                processed_content.append(element.get_text().strip())
            elif element.name == 'code':
                processed_content.append(f"Code: {element.get_text().strip()}")
        
        return "\n".join(processed_content)
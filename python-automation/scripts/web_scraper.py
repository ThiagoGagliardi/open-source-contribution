#!/usr/bin/env python3
"""
Web Scraper Automático
Extrai dados de websites e salva em formato estruturado.

Uso:
    python web_scraper.py --url "https://exemplo.com" --output data.json
"""

import requests
from bs4 import BeautifulSoup
import json
import argparse
from datetime import datetime
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WebScraper:
    """Classe principal para web scraping."""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def fetch_page(self, url: str) -> str:
        """Faz o download do conteúdo da página."""
        try:
            logger.info(f"Acessando: {url}")
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            logger.error(f"Erro ao acessar {url}: {e}")
            raise
    
    def extract_data(self, html: str) -> dict:
        """Extrai dados estruturados do HTML."""
        soup = BeautifulSoup(html, 'lxml')
        
        # Extração genérica (personalize conforme necessário)
        data = {
            'title': soup.title.string if soup.title else 'Sem título',
            'links': [],
            'headings': {
                'h1': [h1.text.strip() for h1 in soup.find_all('h1')],
                'h2': [h2.text.strip() for h2 in soup.find_all('h2')],
            },
            'paragraphs': [p.text.strip() for p in soup.find_all('p')[:10]],
            'scraped_at': datetime.now().isoformat()
        }
        
        # Extrair links
        for link in soup.find_all('a', href=True)[:20]:
            data['links'].append({
                'text': link.text.strip(),
                'url': link['href']
            })
        
        return data
    
    def scrape(self, output_file: str = None) -> dict:
        """Executa o scraping completo."""
        html = self.fetch_page(self.base_url)
        data = self.extract_data(html)
        data['source_url'] = self.base_url
        
        if output_file:
            self.save_data(data, output_file)
        
        return data
    
    def save_data(self, data: dict, filepath: str):
        """Salva os dados em arquivo JSON."""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"Dados salvos em: {filepath}")
        except IOError as e:
            logger.error(f"Erro ao salvar arquivo: {e}")
            raise


def main():
    parser = argparse.ArgumentParser(description='Web Scraper Automático')
    parser.add_argument('--url', required=True, help='URL para scrapar')
    parser.add_argument('--output', '-o', default='output/scraped_data.json',
                       help='Arquivo de saída (JSON)')
    
    args = parser.parse_args()
    
    try:
        scraper = WebScraper(args.url)
        data = scraper.scrape(args.output)
        
        print("\n✅ Scraping concluído!")
        print(f"📊 Título: {data['title']}")
        print(f"🔗 Links encontrados: {len(data['links'])}")
        print(f"💾 Dados salvos em: {args.output}")
        
    except Exception as e:
        logger.error(f"Erro durante scraping: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    exit(main())

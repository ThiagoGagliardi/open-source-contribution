# Contribuição Open Source — Desafio DIO

Repositório criado para o desafio de contribuição em projeto open source da DIO (Digital Innovation One).

## O que tem aqui

Este repositório reúne materiais de estudo e exemplos usados durante o desafio. Seja direto sobre o que é o quê:

- `python-automation/scripts/web_scraper.py` — o único script Python funcional do repositório: um web scraper com `requests` e `BeautifulSoup` que extrai título, links e títulos de uma página e salva o resultado em JSON. Rode com `python scripts/web_scraper.py --url "https://exemplo.com" --output data.json` (requer `requests` e `beautifulsoup4`).
- `python-automation/requirements.txt` — dependências do script acima.
- `devops-configs/` — exemplos de configuração: `Dockerfile` e `docker-compose.yml`, manifesto de deployment Kubernetes e pipeline de GitHub Actions. São exemplos de referência, não um deploy ativo.
- `ai-powered-dashboard/`, `api-rest-node/` e `dev-portfolio/` — apenas estrutura inicial e README de cada exemplo (pacote e descrição). Não há código-fonte de aplicação nesses três: não há `src/`, rotas, testes ou build funcional. Não os trate como projetos prontos.
- `.gitignore` — padrão para Node, Python e editores.

## Como usar

```bash
git clone https://github.com/ThiagoGagliardi/open-source-contribution.git
cd open-source-contribution
```

Para o scraper:

```bash
cd python-automation
pip install -r requirements.txt
python scripts/web_scraper.py --url "https://exemplo.com" --output scraped_data.json
```

## Sobre o repositório

Projeto de estudo, em andamento. O objetivo era praticar contribuição open source, organização de repositório e documentação — não é um produto, nem uma coleção de aplicações prontas.

## Autor

Thiago da Silva Gagliardi — [ThiagoGagliardi](https://github.com/ThiagoGagliardi)

.DEFAULT_GOAL := help
COMPOSE := docker compose
RUN     := $(COMPOSE) run --rm app
RUNP    := $(COMPOSE) run --rm --service-ports app

.PHONY: help secrets build up down run check streamlit shell python test lint format logs clean

help: ## Muestra esta ayuda
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

secrets: ## Pide y guarda las keys que falten en secrets/ (OpenAI, Gemini)
	@for s in openai gemini; do \
		f=secrets/$${s}_api_key.txt; \
		if [ ! -s $$f ]; then \
			read -r -s -p "$$(echo $$s | tr a-z A-Z)_API_KEY (enter para omitir): " k; echo; \
			printf '%s' "$$k" > $$f; chmod 600 $$f; \
		fi; \
	done; echo "secrets listos"

build: ## Construye la imagen Docker
	$(COMPOSE) build

up: ## Levanta el contenedor en segundo plano
	$(COMPOSE) up -d

down: ## Detiene y elimina los contenedores
	$(COMPOSE) down

run: ## Lista skills, o ejecuta una: make run ARGS='resumir "texto"'
	$(RUN) python -m app.main $(ARGS)

check: ## Verifica versiones de LangChain y el modelo configurado
	$(RUN) python -m app.main --check

streamlit: ## Levanta la UI en http://localhost:8501
	$(RUNP) streamlit run app/ui.py --server.address 0.0.0.0 --server.port 8501

shell: ## Abre bash dentro del contenedor con el puerto 8501 publicado
	$(RUNP) bash

python: ## Abre un REPL de IPython dentro del contenedor
	$(RUN) ipython

test: ## Ejecuta los tests con pytest
	$(RUN) pytest -v

lint: ## Revisa el codigo con ruff
	$(RUN) ruff check .

format: ## Formatea el codigo con ruff
	$(RUN) ruff format . && $(RUN) ruff check --fix .

logs: ## Muestra los logs del contenedor
	$(COMPOSE) logs -f app

clean: ## Elimina contenedores, imagen y caches
	$(COMPOSE) down --rmi local --volumes --remove-orphans
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .ruff_cache *.egg-info

.PHONY: up down ingest query eval

up:
	docker compose up -d

down:
	docker compose down

ingest:
	python -m src.ingest

query:
	python cli.py "$(Q)"

eval:
	python -m eval.run_eval

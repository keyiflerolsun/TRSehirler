# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

.DEFAULT_GOAL := help

help: ## Hedefleri listeler
	@grep -hE '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*## /\t/' | expand -t 12

test: ## Testleri koşar, sonunda en yavaş 15 testi yazar
	@uv run --isolated python -m unittest discover --durations 15 -s tests

update: ## Mahalle tablolarını güncel açık veriyle tamamlar
	@uv run --isolated python tools/update_tables.py

build: ## Paketi derler (dist/)
	@uv build

clean: ## Derleme artıklarını siler
	@rm -rf dist

.PHONY: help test update build clean

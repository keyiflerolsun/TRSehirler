# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

# Projede elle koşulan her şey burada. Çıktı stili dotfiles'ın ~/.local/lib/KekikStil.sh'ı; yoksa ya da eskiyse iner.
SHELL         := /bin/bash
.SHELLFLAGS   := -euo pipefail -c
.DEFAULT_GOAL := help
STIL          := grep -qs '^hedefler()' ~/.local/lib/KekikStil.sh || curl -fsSL --connect-timeout 5 --remove-on-error --create-dirs -o ~/.local/lib/KekikStil.sh https://raw.githubusercontent.com/keyiflerolsun/.dotfiles/master/.dots/.local/lib/KekikStil.sh; source ~/.local/lib/KekikStil.sh

help:
	@$(STIL)
	baslik "trsehirler" "Türkiye'nin il, ilçe ve mahalleleri"
	hedefler Makefile

##@ GELİŞTİRME
test: ## Testleri koşar, sonunda en yavaş 15 testi yazar
	@uv run --isolated python -m unittest discover --durations 15 -s tests

update: ## Mahalle tablolarını güncel açık veriyle tamamlar
	@uv run --isolated python tools/update_tables.py

build: ## Paketi derler (dist/)
	@uv build

clean: ## Derleme artıklarını siler
	@rm -rf dist

.ONESHELL:
.PHONY: help test update build clean

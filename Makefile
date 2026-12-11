# Host-only convenience wrappers around `uv` and `docker compose`.
# CI invokes `uv` directly and never calls `make`.

.PHONY: install build run serve site shell spellcheck catalog i18n i18n-status

# zensical.toml loads git_info from here
export PYTHONPATH := overrides/hooks

install:
	uv sync

build:
	uv run zensical build --clean

run: serve

serve:
	docker compose up

# Full pipeline, mirrors .github/workflows/publish.yml
site:
	docker compose run --rm --entrypoint sh docs -c "\
	  python3 overrides/hooks/product_catalog.py && \
	  python3 overrides/hooks/blog_posts.py && \
	  zensical build --clean && \
	  python3 overrides/hooks/llms_txt.py && \
	  python3 scripts/i18n.py build"

# Translated sites (site/es, site/fr, site/de, site/pt); English site must exist in site/
i18n:
	uv run python scripts/i18n.py build

i18n-status:
	uv run python scripts/i18n.py status

shell:
	docker compose run --rm --entrypoint sh docs

catalog:
	docker compose run --rm --entrypoint python3 docs overrides/hooks/product_catalog.py

# Needs aspell + aspell-en installed on the host
spellcheck:
	uv run --group spellcheck pyspelling --config .spellcheck.yml --spellchecker aspell --name Markdown

UV ?= uv
RUN = $(UV) run --locked
EXPLORER_ROOT ?= ../okf-explorer
SITE ?= https://chris-page-gov.github.io/okf-uk-national-curriculum/
EXPLORER_SITE ?= https://chris-page-gov.github.io/okf-explorer/explore/

.PHONY: check build browser verify-live

check:
	$(RUN) ruff check scripts evaluation/hosted --exclude check_producer_tracking.py
	$(RUN) --script scripts/check_producer_tracking.py
	$(RUN) python scripts/check.py
	$(RUN) python scripts/source_graphs.py
	$(RUN) python scripts/ai_comparison.py --check
	$(RUN) python scripts/check_ai_comparison.py
	$(RUN) python evaluation/ai-comparison/check.py
	$(RUN) python scripts/check_mcp.py
	$(RUN) python scripts/grounded_client.py
	$(RUN) python scripts/check_evaluation.py
	$(RUN) python scripts/check_gemma_personas.py
	$(RUN) python scripts/check_blind_models.py
	$(RUN) python scripts/hosted_comparison.py
	$(RUN) python scripts/case_comparisons.py --check
	$(RUN) python scripts/walkthroughs.py --check
	$(RUN) python scripts/release_checks.py
	npm test

build:
	$(RUN) python scripts/build.py
	$(RUN) python scripts/build_explorer.py --explorer "$(EXPLORER_ROOT)"
	$(RUN) python scripts/editorial.py
	$(RUN) python scripts/evaluation_graph.py
	$(RUN) python scripts/walkthroughs.py
	$(RUN) python scripts/case_comparisons.py
	$(RUN) python scripts/ai_comparison.py

browser:
	node scripts/walkthrough_browser.cjs "$(SITE)" $(BROWSER_REPORT)
	node scripts/browser_check.cjs "$(SITE)" "$(EXPLORER_SITE)" $(ATLAS_REPORT)

verify-live:
	$(if $(EVIDENCE_DIR),mkdir -p "$(EVIDENCE_DIR)")
	$(RUN) python scripts/check_public.py "$(REVISION)" $(if $(EVIDENCE_DIR),--output "$(EVIDENCE_DIR)/served-bytes.json")
	$(MAKE) browser $(if $(EVIDENCE_DIR),BROWSER_REPORT='"$(EVIDENCE_DIR)/walkthrough-browser.json"' ATLAS_REPORT='"$(EVIDENCE_DIR)/atlas-explorer.json"')
	node scripts/check_registration.cjs $(if $(EVIDENCE_DIR),"$(EVIDENCE_DIR)/registration.json")

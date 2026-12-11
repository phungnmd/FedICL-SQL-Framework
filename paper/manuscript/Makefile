# FedExec-SQL manuscript. Run from paper/manuscript.
#   make            the PDF (build/main.pdf); stops on an undefined reference; a number that
#                   waits for its result prints as ?? (STRICT=1, used by submit, stops on it)
#                   and a guess written with \expect{value} prints as value?? and counts the same
#   make numbers    macros, tables and settings from the committed results and configs, and
#                   generated/results.md, the results the paper uses in one file
#   make figures    the result charts and copies of the diagrams
#                   (drawn in paper/figures, rendered there with render.py)
#   make floats     every table and figure on its own, for reading the cells
#   make lint       the checks of tools/lint.py
#   make inventory  macros and \cite keys of every section, for a before/after diff
#   make overlap    runs of five or more words that a section shares with the closest papers
#                   (their arXiv sources in .sources/, outside Git: 2411.05199, 2402.06954)
#                   and with the example papers (.sources/examples/)
#   make submit     the flat one-directory source the journal asks for, compiled
#   make repo-docs  copies build/extended.pdf, the extended results, into the code repository
# The journal is CMC (owner, 2026-11-27): main.tex on the Tech Science Press class in
# Definitions/.
MAIN    := main
STYLE   := $(wildcard Definitions/*)
# the extended results for the code repository: a PDF of its own (build/extended.pdf), built with the
# manuscript because the two read each other's labels (xr)
SUPP    := extended
BUILD   := build
# STRICT=1 stops on a number without a committed result; a draft prints it as ??, or as
# value?? where \expect{value} gives a guess
STRICT  ?= 0
PYTHON  ?= python3
# matplotlib is not in the project environments; uv provides it for the charts
PLOT_PY ?= uv run --no-project --with matplotlib==3.10.8 python
# The LaTeX3 files of the distribution go first in the search path: a newer copy in a user
# tree does not match the format and stops the class (it loads expl3.sty through enotez).
TEXDIST := $(shell kpsewhich -var-value TEXMFDIST)
export TEXINPUTS := $(TEXDIST)/tex/latex/l3kernel//:$(TEXDIST)/tex/latex/l3packages//:$(TEXDIST)/tex/latex/l3backend//:$(TEXINPUTS)
LATEX   := pdflatex -interaction=nonstopmode -halt-on-error -file-line-error
SOURCES := $(MAIN).tex macros.tex references.bib $(wildcard sections/*.tex) \
           $(wildcard generated/*.tex) $(wildcard figures/*.pdf) $(STYLE)

.PHONY: all pdf numbers figures floats lint inventory overlap submit clean repo-docs

all: pdf

pdf: $(BUILD)/$(MAIN).pdf

$(BUILD)/$(MAIN).pdf: $(SOURCES) $(SUPP).tex
	@mkdir -p $(BUILD)
	$(LATEX) -output-directory=$(BUILD) $(SUPP).tex > $(BUILD)/supp1.out || (tail -30 $(BUILD)/supp1.out; exit 1)
	$(LATEX) -output-directory=$(BUILD) $(MAIN).tex > $(BUILD)/pass1.out || (tail -30 $(BUILD)/pass1.out; exit 1)
	@if grep -q '\\citation' $(BUILD)/$(MAIN).aux; then bibtex $(BUILD)/$(MAIN) > $(BUILD)/bibtex.out || (cat $(BUILD)/bibtex.out; exit 1); \
	   else rm -f $(BUILD)/$(MAIN).bbl; fi
	$(LATEX) -output-directory=$(BUILD) $(MAIN).tex > $(BUILD)/pass2.out || (tail -30 $(BUILD)/pass2.out; exit 1)
	$(LATEX) -output-directory=$(BUILD) $(SUPP).tex > $(BUILD)/supp2.out || (tail -30 $(BUILD)/supp2.out; exit 1)
	$(LATEX) -output-directory=$(BUILD) $(MAIN).tex > $(BUILD)/pass3.out || (tail -30 $(BUILD)/pass3.out; exit 1)
	$(LATEX) -output-directory=$(BUILD) $(SUPP).tex > $(BUILD)/supp3.out || (tail -30 $(BUILD)/supp3.out; exit 1)
	@n=$$(grep -c -E "Warning: (Reference|Citation) .* undefined" $(BUILD)/$(SUPP).log); \
	   if [ "$$n" -gt 0 ] && [ "$(STRICT)" != "1" ]; then echo "draft: $$n undefined references in the Supplementary Materials print as ??"; fi
	@if [ "$(STRICT)" = "1" ] && grep -n -E "Warning: (Reference|Citation) .* undefined" $(BUILD)/$(SUPP).log; then \
	   echo "STOP: undefined reference or number in the Supplementary Materials (lines above)"; exit 1; fi
	@echo "Extended results: $$(grep -o 'Output written on .*' $(BUILD)/$(SUPP).log | grep -o '[0-9]* page')s, $(BUILD)/$(SUPP).pdf"
	@n=$$(grep -c "No committed number" $(BUILD)/$(MAIN).log); if [ "$$n" -gt 0 ]; then \
	   if [ "$(STRICT)" = "1" ]; then grep -n "No committed number" $(BUILD)/$(MAIN).log; \
	     echo "STOP: $$n numbers have no committed result"; exit 1; \
	   else echo "draft: $$n numbers wait for a committed result and print as ??"; fi; fi
	@if grep -q "Abstract not written" $(BUILD)/$(MAIN).log; then \
	   if [ "$(STRICT)" = "1" ]; then echo "STOP: the abstract is not written"; exit 1; \
	   else echo "draft: the abstract is not written and prints as ??"; fi; fi
	@n=$$(grep -c -E "Warning: (Reference|Citation) .* undefined" $(BUILD)/$(MAIN).log); \
	   if [ "$$n" -gt 0 ] && [ "$(STRICT)" != "1" ]; then echo "draft: $$n undefined references or citations print as ??"; fi
	@if [ "$(STRICT)" = "1" ] && grep -n -E "Warning: (Reference|Citation) .* undefined" $(BUILD)/$(MAIN).log; then \
	   echo "STOP: undefined reference, citation or number (lines above)"; rm -f $@; exit 1; fi
	@$(PYTHON) tools/pages.py $(BUILD)/$(MAIN).log

# the extended results, as the code repository keeps them (docs/extended_results/)
repo-docs: pdf
	cp $(BUILD)/$(SUPP).pdf ../../fedicl-sql/docs/extended_results/extended_results.pdf

numbers:
	$(PYTHON) tools/paper_settings.py
	$(PYTHON) tools/paper_numbers.py

figures:
	$(PLOT_PY) tools/charts.py
	cp ../figures/fig_method_overview.pdf figures/fig_method_overview.pdf
	cp ../figures/fig_idea.pdf figures/fig_idea.pdf

floats: 
	@mkdir -p $(BUILD)
	$(LATEX) -output-directory=$(BUILD) floats.tex > $(BUILD)/floats.stdout || (tail -30 $(BUILD)/floats.stdout; exit 1)
	$(LATEX) -output-directory=$(BUILD) floats.tex > $(BUILD)/floats.stdout || (tail -30 $(BUILD)/floats.stdout; exit 1)
	@echo "$(BUILD)/floats.pdf"

lint:
	$(PYTHON) tools/lint.py

inventory:
	$(PYTHON) tools/lint.py --inventory > $(BUILD)/inventory.txt
	@echo "$(BUILD)/inventory.txt"

# (not the earlier sections of the paper, kept in .sources/v5_sections/ as a source of checked facts)
CLOSEST  := $(shell find .sources -name '*.tex' -not -path '.sources/v5_sections/*' 2>/dev/null)
# the example papers, as text
EXAMPLES := $(patsubst %.pdf,%.txt,$(wildcard .sources/examples/*.pdf))
.sources/examples/%.txt: .sources/examples/%.pdf
	pdftotext $< $@
overlap: $(EXAMPLES)
	@test -n "$(CLOSEST)" || (echo "STOP: no sources in .sources/ (arXiv 2411.05199 and 2402.06954)"; exit 1)
	@for f in sections/0*.tex; do $(PYTHON) tools/overlap.py $$f $(CLOSEST) $(EXAMPLES) | sed 's/ found in .*//'; done

submit:
	$(MAKE) -B pdf STRICT=1
	$(PYTHON) tools/flatten.py

clean:
	rm -rf $(BUILD) submit

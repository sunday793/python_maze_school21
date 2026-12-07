# Makefile for the Maze project (Python + Tkinter GUI)
# Project root is the current directory (src/); the Python package is maze_generator/

APP_NAME      := maze_generator
MAIN          := $(APP_NAME)/main.py
PACKAGE_DIR   := $(APP_NAME)

PYTHON        := python3
PIP           := $(PYTHON) -m pip
PYTEST        := $(PYTHON) -m pytest

# Installation directory (must NOT be the build directory)
INSTALL_DIR   ?= $(HOME)/.local/bin
INSTALL_LIB   ?= $(HOME)/.local/lib/$(APP_NAME)

# Distribution settings
DIST_DIR      := dist
DIST_NAME     := $(APP_NAME)
DIST_VERSION  := 1.0.0
DIST_ARCHIVE  := $(DIST_DIR)/$(DIST_NAME)-$(DIST_VERSION).tar.gz

# Documentation settings
DOCS_DIR      := docs
DOCS_BUILD    := $(DOCS_DIR)/_build

.PHONY: all install uninstall clean dvi dist tests run lint format help

# Default target: build and verify the project
all: tests

# Install the application into INSTALL_DIR (outside the build directory)
install:
	@echo ">>> Installing $(APP_NAME) to $(INSTALL_DIR)"
	mkdir -p "$(INSTALL_DIR)"
	mkdir -p "$(INSTALL_LIB)"
	cp -R "$(PACKAGE_DIR)" "$(INSTALL_LIB)/"
	@printf '#!/bin/sh\ncd "%s" && exec %s -m %s.main "$$@"\n' \
		"$(INSTALL_LIB)" "$(PYTHON)" "$(APP_NAME)" > "$(INSTALL_DIR)/$(APP_NAME)"
	chmod +x "$(INSTALL_DIR)/$(APP_NAME)"
	@echo ">>> Installed. Run: $(INSTALL_DIR)/$(APP_NAME)"

# Remove installed files created by 'make install'
uninstall:
	@echo ">>> Uninstalling $(APP_NAME)"
	rm -f "$(INSTALL_DIR)/$(APP_NAME)"
	rm -rf "$(INSTALL_LIB)"
	@echo ">>> Done"

# Remove build artifacts and temporary files
clean:
	@echo ">>> Cleaning build artifacts"
	find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name '*.pyc' -delete 2>/dev/null || true
	rm -rf .pytest_cache .coverage htmlcov build *.egg-info
	rm -rf "$(DIST_DIR)"
	rm -rf "$(DOCS_BUILD)"
	@echo ">>> Clean"

# Build documentation (HTML via pydoc) into docs/_build/
dvi:
	@echo ">>> Building documentation"
	mkdir -p "$(DOCS_BUILD)"
	$(PYTHON) -m pydoc -w $(PACKAGE_DIR) 2>/dev/null || true
	mv -f *.html "$(DOCS_BUILD)/" 2>/dev/null || true
	@echo ">>> Docs: $(DOCS_BUILD)/index.html"

# Build a source distribution archive (tar.gz) in dist/
dist: clean
	@echo ">>> Building distribution $(DIST_ARCHIVE)"
	mkdir -p "$(DIST_DIR)"
	tar --exclude='__pycache__' \
	    --exclude='*.pyc' \
	    --exclude='.pytest_cache' \
	    --exclude='.coverage' \
	    --exclude='htmlcov' \
	    --exclude='.git' \
	    --exclude='$(DIST_DIR)' \
	    -czf "$(DIST_ARCHIVE)" \
	    $(PACKAGE_DIR) Makefile pyproject.toml requirements.txt README.md 2>/dev/null || \
	tar -czf "$(DIST_ARCHIVE)" $(PACKAGE_DIR) Makefile pyproject.toml requirements.txt
	@echo ">>> Dist: $(DIST_ARCHIVE)"

# Run the test suite with coverage report
tests:
	@echo ">>> Running tests"
	$(PYTEST) $(PACKAGE_DIR)/tests/ --cov=$(PACKAGE_DIR) --cov-report=term-missing

# Run the application
run:
	$(PYTHON) -m $(APP_NAME).main

# Run the linter (flake8)
lint:
	$(PYTHON) -m flake8 $(PACKAGE_DIR)

# Format the code (black)
format:
	$(PYTHON) -m black $(PACKAGE_DIR)

# Show available targets
help:
	@echo "Targets: all install uninstall clean dvi dist tests run lint format"
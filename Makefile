
PYTHON = python

.PHONY: help install run test clean

help:
	@echo "Available commands:"
	@echo "  make install - Install Python dependencies"
	@echo "  make run     - Run the main program"
	@echo "  make test    - Run unit tests"
	@echo "  make clean   - Remove temporary files"

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) run.py

test:
	$(PYTHON) -m unittest discover -s tests

clean:
	$(PYTHON) -c "import shutil; shutil.rmtree('__pycache__', ignore_errors=True)"

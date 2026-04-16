.PHONY: install run clean

install:
	pip install -e .

run:
	@echo "Running Auto-ARIMAX analysis on macro data..."
	python inflation.py

clean:
	rm -rf __pycache__
	rm -rf *.egg-info

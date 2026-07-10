PYTHON ?= python3
PORT ?= 8080

.PHONY: setup validate build test serve clean release check-generated

setup:
	$(PYTHON) scripts/check_environment.py

validate:
	$(PYTHON) scripts/generate_learning_audit.py --check
	$(PYTHON) scripts/validate.py

build: validate
	$(PYTHON) scripts/build.py

test:
	$(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) scripts/check_generated.py

serve:
	$(PYTHON) -m http.server -d site $(PORT)

clean:
	$(PYTHON) scripts/clean.py

release:
	$(PYTHON) scripts/release.py

check-generated:
	$(PYTHON) scripts/check_generated.py

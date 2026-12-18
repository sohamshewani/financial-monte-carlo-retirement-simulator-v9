all:
	make install
	make test
	make build
install:
	pip install -r requirements.txt
	# Additional install steps can be added here
test:
	python -m pytest tests/
	# Additional test steps can be added here
build:
	python setup.py build
	# Additional build steps can be added here
-include .env
CI_PIPELINE_ID ?= latest
APP_NAME=$(REPOSITORY_URL)/ci/deps_document_layout:$(CI_PIPELINE_ID)
PROJECT_DIRECTORY_NAME=deps_document_layout
HOST_UID=$(shell id -u ${USER})
HOST_GID=$(shell id -g ${USER})
HOST_UGID=$(HOST_UID):$(HOST_GID)

NO_DEV_DOCKER_IMAGE = document_layout
DEV_DOCKER_IMAGE=$(APP_NAME)

REQUIREMENTS_TXT_VOLUME_PASSING = -v '$(shell pwd)/requirements.txt:/app/requirements.txt'
PROJECT_DIRECTORY_VOLUME_PASSING = -v '$(shell pwd)/$(PROJECT_DIRECTORY_NAME):/app/$(PROJECT_DIRECTORY_NAME)'
TESTS_VOLUME_PASSING = -v '$(shell pwd)/tests:/app/tests'

.PHONY: build-tests
build-tests:
	@#@ Build project for tests
	docker build --target develop --build-arg REPOSITORY_URL=${REPOSITORY_URL} -t $(APP_NAME) .

.PHONY: poetry-bash
poetry-bash:
	@#@ Run poetry environment
	docker build --target develop --build-arg REPOSITORY_URL=${REPOSITORY_URL} -t $(APP_NAME) .
	docker run -v $(PWD):/app --rm -it $(APP_NAME) bash

.PHONY: mypy-check
mypy-check:
	@#@ Run typechecking using mypy
	docker run -t --rm $(APP_NAME) mypy .

.PHONY: lint
lint:
	@#@ Run linter
	docker run -t --rm $(APP_NAME) flake8 .

.PHONY: format
format:
	@#@ Run formatting using black and isort
	docker run -u $(HOST_UGID) $(PROJECT_DIRECTORY_VOLUME_PASSING) $(TESTS_VOLUME_PASSING) --rm -it $(APP_NAME) \
		sh -c "black -l 120 -t py39 . && isort --settings-path /app/setup.cfg ."

.PHONY: format-check
format-check:
	@#@ Run formatting using black and isort
	docker run -t --rm $(APP_NAME) \
		sh -c "black -l 120 -t py39 --check . && isort --settings-path /app/setup.cfg --check ."

.PHONY: tests
tests: | build-tests
	docker run -t --rm $(APP_NAME) coverage run -m pytest tests/

.PHONY: tests-with-coverage
tests-with-coverage:
	@#@ Test coverage
	docker run -t --rm $(APP_NAME) sh -c "coverage run -m pytest tests/ && coverage report -m"

.PHONY: shell
shell:
	@#@ Open poetry shell
	docker run $(PROJECT_DIRECTORY_VOLUME_PASSING) $(TESTS_VOLUME_PASSING) --rm -it $(APP_NAME) bash

.PHONY: ci
ci: | build-tests format-check lint mypy-check tests-with-coverage requirements-lock
	@#@ Run CI checks
	@echo "Done"

.PHONY: build-no-dev
build-no-dev:
	docker build --cache-from $(APP_NAME) --target build --build-arg REPOSITORY_URL=${REPOSITORY_URL} -t $(NO_DEV_DOCKER_IMAGE):latest .

.PHONY: requirements-lock
requirements-lock: | build-no-dev
	docker run -t --rm $(REQUIREMENTS_TXT_VOLUME_PASSING) $(NO_DEV_DOCKER_IMAGE) \
		sh -c "pip list --format=freeze > requirements.txt"

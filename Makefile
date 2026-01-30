run:
	python -m pipelines.flow

init:
	python -m pipelines.load_raw

transform:
	python -m pipelines.transform

checks:
	python -m pipelines.checks

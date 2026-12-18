.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2030 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2030 demo
grafico:
	./bin/ara2030 grafico assets/grafico.svg
serve:
	./bin/ara2030 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2030 grafico /tmp/ara2030-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2030-grafico-check.svg
	./bin/ara2030 demo > /dev/null
	./bin/ara2030 simulate exemplo/fleet.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

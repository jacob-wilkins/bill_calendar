.PHONY: run clean

run:
	python build_app.py

clean:
	rm -rf build dist *.spec
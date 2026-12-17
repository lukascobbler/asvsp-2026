# ASVSP 2026

## Rendering the presentation

Run `presentation/render.sh` for rendering the PDF that represents the project presentation. Use `--only-html` to render only the HTML Quarto file. Use `./render.sh ads | system_architecture | eventify` to render only that presentation, otherwise it renders the whole presentation by default (`eventify`). 

Requires:
- `quarto`
- `npx` (`node`)
- `quarto install tinytex`
- `quarto install chrome-headless-shell`

## Downloading the reference dataset

In the `dataset/` directory, there is a Python file:
- `dw_master_dataset.py` - downloading the master dataset containing US specific geographical codenames (state, county and forecast zone identificators)

Before running, install the required libraries by running: `pip install -r requirements.txt`.

## Running the project

Under the `project_implementation/` directory, the code for the project implementation can be found. Running the project requires `docker` and `docker compose`. There are 40+ containers, so a heavier machine is required.

The project is decomposed into profiles which allow running separate parts of the application:
- `ha-hdfs`
- `spark`
- `airflow`
- ...

Some profiles depend on other profiles to be able to run properly (`airflow` requires `spark` which in turn requires `ha-hdfs`).

### Useful links

`localhost:8080` represents the Apache Airflow information web app.

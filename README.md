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

Under the `project_implementation/` directory, the code for the project implementation can be found. Running the project requires `docker` and `docker compose`. There are 100+ containers, so a heavier machine is required. 

### Running

- Run `docker compose up` to download, build and run all images from the `services/` folder.

### Useful ports on the local machine

- `localhost:8080` is the Apache Airflow information web app.
- `localhost:4040` is the Spark Connect information web app.
- `localhost:15002` is the Spark Connect execution port.
- `localhost:8081` is the Trino connection and execution port.
- `localhost:8092` is the Kafka Kafbat UI web app.
- `localhost:8000` is the FastAPI backend.
- `localhost:3000` is the React web application served through Nginx.
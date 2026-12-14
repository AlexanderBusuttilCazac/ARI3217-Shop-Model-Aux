# ARI3217-Shop-Model-Aux
 

## The pipeline

| Command | What it does |
|---|---|
| `make install` | Installs the pinned packages and this project |
| `make lint` | Checks the code for errors with ruff |
| `make test` | Runs the tests |
| `make validate` | Checks the data files are valid |
| `make gate` | Trains the model and checks it scores well enough on newer data |
| `make build` | Builds the Docker image, tagged with the version |
| `make up` | Starts the services with that version |
| `make version` | Prints the version from `pyproject.toml` |
| `make ci` | Runs lint, test, validate, gate and build, stopping at the first failure |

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
| `make publish` | Uploads the built image, under both of its tags, to the registry |
| `make train` | Trains the model and records the run in MLflow |
| `make register` | Trains, then registers that run if it passed the gate and the code is committed |
| `make version` | Prints the version from `pyproject.toml` |
| `make ci` | Runs lint, test, validate, gate and build, stopping at the first failure |

## Continuous integration

GitHub Actions ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs `make ci` on every push and pull request,
on a fresh machine that only has what is in this repository. The `main` branch requires the `ci` check to pass before a
pull request is merged, although the repository owner can override this.

A push to `main` that passes every check also publishes the image to
`ghcr.io/alexanderbusuttilcazac/shop-model`, tagged with the version and with the version plus the commit.

To release a new version, change `version` in `pyproject.toml` and merge or push that change to `main`. The image tags
and the model version reported by the API follow from it.

## Tracking and registering models

MLflow records every training run and keeps the registry. It runs as a service next to the database, and its page is
at <http://localhost:5000>, reachable from this computer only.

```
docker compose up -d                                  # database, API and MLflow
docker compose --profile monitoring up -d             # also Prometheus and Grafana
```

On a database volume created before Session 6, create MLflow's database once with
`docker compose exec db createdb -U shop mlflow`.

```
shop-train --train-start 2026-08-03                   # train and record one run
shop-registry register                                # register that run
shop-registry alias champion 2                        # point the champion alias at version 2
shop-registry show                                    # list versions and aliases
```

`make register` trains and registers in one step. A run is refused if it failed the quality gate or came from
uncommitted code; it stays recorded in MLflow either way.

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

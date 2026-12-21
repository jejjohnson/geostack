# Getting Started

## Prerequisites

Install [Pixi](https://pixi.sh) for environment management:

```bash
curl -fsSL https://pixi.sh/install.sh | bash
```

## Installation

Clone the repository and install the environment:

```bash
git clone --recurse-submodules https://github.com/jejjohnson/geostack
cd geostack
# already cloned? git submodule update --init
pixi install
```

## Running Experiments

Each experiment is 1) a script (or a notebook) which composes the upstream libraries, 2) a config in `configs/` and 3) a stage in `dvc.yaml` (see the `add-experiment` skill). We list the stages and run one with:

```bash
pixi run dvc stage list
pixi run dvc repro sar_geocoding_prototype
```

The comments in `dvc.yaml` say what a stage needs. For instance, `sar_terrain_correction_data` downloads its scene from ASF and needs an Earthdata login.

## Notebook Environments

### JupyterLab

```bash
pixi run -e jupyterlab lab
```

The server holds no stack; notebooks run in a kernel from another environment (`default`, `viz`, `numerics`, `geoml`, `geomodels`). See [JupyterLab and the viz environment](jupyterlab.md).

### Marimo

```bash
pixi run -e marimo marimo-edit
```

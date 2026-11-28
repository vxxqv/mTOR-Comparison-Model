# mTOR comparison model

[![Repository checks](https://github.com/vxxqv/mTOR-Comparison-Model/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vxxqv/mTOR-Comparison-Model/actions/workflows/ci.yml)

[Verification and examples](docs/verification.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

[Project overview and example output](https://vxxqv.github.io/#mtor-comparison-model)

A deterministic Python model comparing mTORC1 and mTORC2 signals in a simplified model of hippocampal long-term potentiation. The figures show trajectories generated under the model assumptions.

## Install and run

Run the example from a checkout of the repository.

```bash
python -m pip install -r requirements.txt
python mtor_ltp_simulation.py
```

## Example output

The script prints a table comparing the modeled conditions and saves five figures in `outputs/`. Start with the time courses (`01_time_courses.png`) and the condition comparison (`02_condition_comparison.png`). The folder also includes a balance heatmap, trajectory comparison, and radar plot.

You can inspect the [original saved figures](outputs/) before installing or read the [simulation source](mtor_ltp_simulation.py) for the equations and plotting code.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.

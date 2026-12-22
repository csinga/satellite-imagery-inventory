# Where high-resolution imagery exists

Conservation landscapes · Image inventory

Before planning a survey, I need to know which areas already have usable satellite coverage.

I checked partner archives for acquisition date, sensor, resolution, image quality and geographic footprint. The inventory covered WorldView-1, QuickBird, IKONOS, Landsat and SRTM. Overlaying the footprints reveals gaps that a count of available scenes will miss, especially when several acquisitions cover the same location.

[![Image footprints and four grayscale sample scenes from the archive](https://csinga.github.io/previews/imagery-1.jpg)](https://csinga.github.io/media/imagery-1.jpg)

[Portfolio study](https://csinga.github.io/projects/imagery/) · [Plate 1](https://csinga.github.io/media/imagery-1.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

Two acceptable scenes cover 92% of the study extent. The 1,600 m² of overlap contributes only once to that figure.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python coverage.py
python coverage.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](coverage.py) · [Tests](test_coverage.py)

## How it works

Provide projected rectangular bounds as xmin, ymin, xmax, ymax in metres. Each scene carries a sensor, ISO date, pixel size, cloud percent and extent. After filtering, the algorithm clips scene boxes to the study box. It divides the footprint at every x and y edge and counts each subrectangle once, including gaps.

## Interpretation and limits

Axis-aligned extents can overstate usable area in rotated scenes and around clouds. Use valid-pixel footprints for production work. The transparent coordinate partition is intended for small inventories.

Author · Cedric Singa

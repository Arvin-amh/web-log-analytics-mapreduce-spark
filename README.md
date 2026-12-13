# Web Log and Sensor Analytics with MapReduce and Spark

Two data pipelines cover different inputs. Hadoop Streaming summarizes web access logs, and a PySpark notebook analyzes device metadata and sensor readings with a typed schema.

## What it does

- Uses Hadoop Streaming mappers and reducers to count web requests by IP and time bucket and compute average hourly traffic.
- The independent PySpark notebook analyzes device and sensor datasets. It parses typed input, handles malformed readings, joins device metadata, and aggregates measures such as temperature, humidity, pressure, and battery.
- Uses grouped and windowed Spark operations and records how the notebook manages cached data and result output.

## Repository contents

- `phase1-files/` — Python streaming mappers for hour, average hourly traffic, and IP, plus sum and average reducers.
- `phase1-files/Report & Screenshots.pdf` — Recorded Hadoop commands and results.
- `phase2-files/Phase2.ipynb` — Spark session setup, sensor parsing, device metadata joins, windowed aggregation, and notebook output.

## Run or reproduce

For the streaming phase, use Python 3 and the mapper/reducer pairs documented in the report. For the Spark phase, install Java, PySpark, NumPy, pandas, and JupyterLab, point the notebook at the sensor and device CSV inputs, and execute it from the top.

## Notes

The web log and the sensor and device CSV files are external runtime inputs. Match the input format shown by the parsing code before comparing results.

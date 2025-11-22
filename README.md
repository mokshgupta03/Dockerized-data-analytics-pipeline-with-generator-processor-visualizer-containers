

#  Dockerized Data Analytics Pipeline

### *Multi-Container Python Data Processing & Visualization using Docker, Pandas, NumPy, Matplotlib*

---

##  Project Overview

This project implements a **fully automated data analytics pipeline** running on **three Docker containers**:

| Container          | Role                                                       |
| ------------------ | ---------------------------------------------------------- |
| **data-generator** | Generates random datasets (CSV) every minute               |
| **data-processor** | Processes the CSV using Pandas & NumPy and produces charts |
| **visualizer**     | Combines charts into a final `report.png` using Pillow     |

The containers communicate using **shared Docker volumes**, enabling a real-time pipeline that continuously generates, processes, and visualizes data.

---

##  Architecture

```
             +-----------------+
             |  data-generator |
             | (CSV creation)  |
             +--------+--------+
                      |
               Shared Volume
            ./input-data/latest.csv
                      |
             +--------v--------+
             | data-processor  |
             | (Pandas,        |
             |  Matplotlib,    |
             |  Seaborn)       |
             +--------+--------+
                      |
               Shared Volume
              ./output/*.png
                      |
             +--------v--------+
             |   visualizer    |
             | (Pillow report) |
             +-----------------+
```

---


##  Features

* ✔ Multi-container Docker application
* ✔ Automated dataset generation using Pandas + NumPy
* ✔ Statistical summary using Pandas
* ✔ Visualizations using Matplotlib & Seaborn
* ✔ Combined report image using Pillow
* ✔ Real-time processing triggered by CSV updates
* ✔ Persistent storage using host-mounted volumes


---

##  Outputs


| File          | Description                           |
| ------------- | ------------------------------------- |
| `summary.csv` | Statistical summary of the dataset    |
| `hist.png`    | Histogram of numeric values           |
| `boxplot.png` | Boxplot of values grouped by category |
| `report.png`  | Combined final report image           |





##  Scripts Overview

###  Data Generator (`generate.py`)

* Creates a CSV every 60 seconds
* Columns: `timestamp`, `value`, `category`

###  Data Processor (`process.py`)

* Watches for updated CSV
* Generates:

  * statistical summary
  * histogram
  * boxplot

###  Visualizer (`visualize.py`)

* Reads generated charts
* Combines them vertically
* Saves final `report.png`
---

##  Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**
* **Pillow**
* **Docker**
* **Docker Compose**


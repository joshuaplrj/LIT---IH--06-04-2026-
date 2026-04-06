from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DatasetSpec:
    key: str
    url: str
    relative_path: str
    description: str
    compressed: bool = False


DATASETS: dict[str, DatasetSpec] = {
    "heart_cleveland": DatasetSpec(
        key="heart_cleveland",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data",
        relative_path="health/processed.cleveland.data",
        description="UCI Heart Disease Cleveland data",
    ),
    "jobshop_orlib_1": DatasetSpec(
        key="jobshop_orlib_1",
        url="https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/jobshop1.txt",
        relative_path="optimization/jobshop1.txt",
        description="OR-Library JSP benchmark set 1",
    ),
    "jobshop_orlib_2": DatasetSpec(
        key="jobshop_orlib_2",
        url="https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/jobshop2.txt",
        relative_path="optimization/jobshop2.txt",
        description="OR-Library JSP Taillard seeds and procedures",
    ),
    "nab_ec2_cpu": DatasetSpec(
        key="nab_ec2_cpu",
        url="https://raw.githubusercontent.com/numenta/NAB/master/data/realAWSCloudwatch/ec2_cpu_utilization_5f5533.csv",
        relative_path="timeseries/nab_ec2_cpu.csv",
        description="NAB AWS CloudWatch CPU utilization time-series",
    ),
    "metro_traffic": DatasetSpec(
        key="metro_traffic",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00492/Metro_Interstate_Traffic_Volume.csv.gz",
        relative_path="timeseries/metro_traffic.csv.gz",
        description="UCI Metro Interstate traffic volume",
        compressed=True,
    ),
    "cisa_kev": DatasetSpec(
        key="cisa_kev",
        url="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
        relative_path="security/cisa_kev.json",
        description="CISA Known Exploited Vulnerabilities feed",
    ),
    "nsl_kdd_train": DatasetSpec(
        key="nsl_kdd_train",
        url="https://raw.githubusercontent.com/defcom17/NSL_KDD/master/KDDTrain%2B.txt",
        relative_path="security/KDDTrain+.txt",
        description="NSL-KDD train set",
    ),
    "nsl_kdd_test": DatasetSpec(
        key="nsl_kdd_test",
        url="https://raw.githubusercontent.com/defcom17/NSL_KDD/master/KDDTest%2B.txt",
        relative_path="security/KDDTest+.txt",
        description="NSL-KDD test set",
    ),
    "newsgroups_json": DatasetSpec(
        key="newsgroups_json",
        url="https://raw.githubusercontent.com/selva86/datasets/master/newsgroups.json",
        relative_path="nlp/newsgroups.json",
        description="20 Newsgroups corpus as JSON",
    ),
    "bank_zip": DatasetSpec(
        key="bank_zip",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00222/bank.zip",
        relative_path="business/bank.zip",
        description="UCI Bank Marketing dataset archive",
        compressed=True,
    ),
    "student_zip": DatasetSpec(
        key="student_zip",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00320/student.zip",
        relative_path="education/student.zip",
        description="UCI Student Performance archive",
        compressed=True,
    ),
    "wine_red": DatasetSpec(
        key="wine_red",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv",
        relative_path="quality/winequality-red.csv",
        description="UCI Wine Quality red",
    ),
    "wine_white": DatasetSpec(
        key="wine_white",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-white.csv",
        relative_path="quality/winequality-white.csv",
        description="UCI Wine Quality white",
    ),
    "energy_complete": DatasetSpec(
        key="energy_complete",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00374/energydata_complete.csv",
        relative_path="energy/energydata_complete.csv",
        description="UCI energy use / weather data",
    ),
    "enb2012": DatasetSpec(
        key="enb2012",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00242/ENB2012_data.xlsx",
        relative_path="energy/ENB2012_data.xlsx",
        description="UCI Energy Efficiency dataset",
    ),
    "concrete_data": DatasetSpec(
        key="concrete_data",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/concrete/compressive/Concrete_Data.xls",
        relative_path="materials/Concrete_Data.xls",
        description="UCI Concrete compressive strength",
    ),
    "ai4i": DatasetSpec(
        key="ai4i",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00601/ai4i2020.csv",
        relative_path="maintenance/ai4i2020.csv",
        description="UCI AI4I 2020 predictive maintenance",
    ),
    "grid_stability": DatasetSpec(
        key="grid_stability",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00471/Data_for_UCI_named.csv",
        relative_path="power/Data_for_UCI_named.csv",
        description="UCI electrical grid stability simulation",
    ),
    "wifi_localization": DatasetSpec(
        key="wifi_localization",
        url="https://archive.ics.uci.edu/ml/machine-learning-databases/00422/wifi_localization.txt",
        relative_path="wireless/wifi_localization.txt",
        description="UCI WiFi localization signal strengths",
    ),
    "meld_train": DatasetSpec(
        key="meld_train",
        url="https://raw.githubusercontent.com/declare-lab/MELD/master/data/MELD/train_sent_emo.csv",
        relative_path="emotion/meld_train.csv",
        description="MELD train split with utterances and emotions",
    ),
    "meld_dev": DatasetSpec(
        key="meld_dev",
        url="https://raw.githubusercontent.com/declare-lab/MELD/master/data/MELD/dev_sent_emo.csv",
        relative_path="emotion/meld_dev.csv",
        description="MELD development split",
    ),
    "meld_test": DatasetSpec(
        key="meld_test",
        url="https://raw.githubusercontent.com/declare-lab/MELD/master/data/MELD/test_sent_emo.csv",
        relative_path="emotion/meld_test.csv",
        description="MELD test split",
    ),
    "owid_co2": DatasetSpec(
        key="owid_co2",
        url="https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv",
        relative_path="esg/owid-co2-data.csv",
        description="OWID CO2 emissions dataset",
    ),
    "sp500_constituents": DatasetSpec(
        key="sp500_constituents",
        url="https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv",
        relative_path="esg/sp500_constituents.csv",
        description="S&P 500 constituents metadata",
    ),
    "openflights_routes": DatasetSpec(
        key="openflights_routes",
        url="https://raw.githubusercontent.com/jpatokal/openflights/master/data/routes.dat",
        relative_path="graphs/openflights_routes.dat",
        description="OpenFlights route edges",
    ),
}


DEFAULT_DATASET_KEYS: tuple[str, ...] = tuple(DATASETS.keys())


def dataset_path(root: Path, key: str) -> Path:
    spec = DATASETS[key]
    return root / spec.relative_path

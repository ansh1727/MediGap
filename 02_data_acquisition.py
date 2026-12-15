# Databricks notebook source
# MAGIC %md
# MAGIC # Day 2 - Government Healthcare Data Acquisition
# MAGIC
# MAGIC ## Step 1 - Data Source Identification
# MAGIC
# MAGIC ### Objective
# MAGIC Identify reliable government datasets for
# MAGIC district-level healthcare resource analysis.
# MAGIC
# MAGIC ### Official Data Sources
# MAGIC
# MAGIC 1. Ministry of Health and Family Welfare
# MAGIC    https://www.mohfw.gov.in/
# MAGIC
# MAGIC 2. Health Management Information System
# MAGIC    https://hmis.mohfw.gov.in/
# MAGIC
# MAGIC 3. Census of India
# MAGIC    https://censusindia.gov.in/
# MAGIC
# MAGIC 4. Open Government Data Platform
# MAGIC    https://data.gov.in/
# MAGIC
# MAGIC 5. Local Government Directory
# MAGIC    https://lgdirectory.gov.in/
# MAGIC
# MAGIC 6. National Health Mission and IPHS
# MAGIC    https://iphs.mohfw.gov.in/
# MAGIC
# MAGIC ### Required Datasets
# MAGIC - District master
# MAGIC - Population
# MAGIC - Healthcare facilities
# MAGIC - Medical staffing
# MAGIC - Healthcare infrastructure
# MAGIC - Healthcare services
# MAGIC - Resource standards
# MAGIC
# MAGIC ### Data Requirements
# MAGIC - Official government sources
# MAGIC - District-level granularity where available
# MAGIC - Documented reporting periods
# MAGIC - Standard geographical identifiers
# MAGIC - No patient-level personal information
# MAGIC
# MAGIC ### Data Challenges
# MAGIC - Missing values
# MAGIC - Different file formats
# MAGIC - District boundary changes
# MAGIC - Different reporting years
# MAGIC - Inconsistent district names
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Data source identification
# MAGIC - Business data requirements
# MAGIC - Data granularity
# MAGIC - Government data acquisition
# MAGIC - Real-world data challenges
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 - District Master Data Acquisition
# MAGIC
# MAGIC ### Dataset
# MAGIC Local Government Directory (LGD) - Districts
# MAGIC
# MAGIC ### Publisher
# MAGIC Ministry of Panchayati Raj, Government of India
# MAGIC
# MAGIC ### Source
# MAGIC https://data.gov.in/resource/local-government-directory-lgd-districts
# MAGIC
# MAGIC ### Local File
# MAGIC data/raw/districts.csv
# MAGIC
# MAGIC ### Update Frequency
# MAGIC Monthly
# MAGIC
# MAGIC ### Important Columns
# MAGIC - state_code
# MAGIC - state_name_english
# MAGIC - district_code
# MAGIC - district_name_english
# MAGIC - state_census2011_code
# MAGIC - district_census2011_code
# MAGIC
# MAGIC ### Business Purpose
# MAGIC Provides standardized geographical identifiers
# MAGIC for integrating healthcare and population datasets.
# MAGIC
# MAGIC ### Planned Silver Table
# MAGIC medigap.silver.dim_district
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Official government data acquisition
# MAGIC - Master data management
# MAGIC - Geographical identifiers
# MAGIC - LGD and Census code mapping
# MAGIC - Preserving original source files
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3 - Population Data Acquisition
# MAGIC
# MAGIC ### Dataset
# MAGIC Primary Census Abstract - State and District Level
# MAGIC
# MAGIC ### Publisher
# MAGIC Office of the Registrar General and Census
# MAGIC Commissioner, India
# MAGIC
# MAGIC ### Official Source
# MAGIC https://censusindia.gov.in/nada/index.php/catalog/6191
# MAGIC
# MAGIC ### Dataset Details
# MAGIC - Census Year: 2011
# MAGIC - File Format: XLSX
# MAGIC - File Name: population_2011.xlsx
# MAGIC - Coverage: India
# MAGIC - Granularity: Country, State and District
# MAGIC
# MAGIC ### Business Purpose
# MAGIC Calculate healthcare resource availability
# MAGIC relative to district population.
# MAGIC
# MAGIC ### Planned KPIs
# MAGIC - Doctors per 10,000 population
# MAGIC - Beds per 10,000 population
# MAGIC - Nurses per 10,000 population
# MAGIC - Healthcare facility density
# MAGIC
# MAGIC ### Data Challenges
# MAGIC - Historical population figures
# MAGIC - District boundary changes
# MAGIC - LGD and Census code mapping
# MAGIC - Different reporting periods
# MAGIC
# MAGIC ### Planned Silver Table
# MAGIC medigap.silver.fact_population
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Census data acquisition
# MAGIC - Demographic data
# MAGIC - Population-based KPIs
# MAGIC - Historical data integration
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4 - Healthcare Infrastructure Acquisition
# MAGIC
# MAGIC ### Source
# MAGIC Ministry of Health and Family Welfare, India
# MAGIC
# MAGIC ### Acquired Datasets
# MAGIC - Health Dynamics of India 2023-24
# MAGIC - Health Dynamics of India 2024-25
# MAGIC
# MAGIC ### Raw Files
# MAGIC - health_dynamics_2024.pdf
# MAGIC - health_dynamics_2025.pdf
# MAGIC
# MAGIC ### Reference Dates
# MAGIC - 31 March 2024
# MAGIC - 31 March 2025
# MAGIC
# MAGIC ### Available Information
# MAGIC - Healthcare facilities
# MAGIC - Hospital beds
# MAGIC - Medical infrastructure
# MAGIC - Doctors and specialists
# MAGIC - Nurses and other medical staff
# MAGIC
# MAGIC ### Data Challenges
# MAGIC - Image-based PDF tables
# MAGIC - Different reporting periods
# MAGIC - Different geographical granularity
# MAGIC - Changes in reporting coverage
# MAGIC
# MAGIC ### Planned Processing
# MAGIC - PDF table extraction
# MAGIC - Pandas data profiling
# MAGIC - Geographical mapping
# MAGIC - Data quality validation
# MAGIC - Delta table ingestion
# MAGIC
# MAGIC ### Planned Silver Table
# MAGIC medigap.silver.fact_healthcare_infrastructure
# MAGIC
# MAGIC ### Status
# MAGIC Source files acquired and inspected.
# MAGIC Detailed data validation is pending.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 5 - Medical Staffing Data Acquisition
# MAGIC
# MAGIC ### Source
# MAGIC Ministry of Health and Family Welfare
# MAGIC
# MAGIC ### Existing Source Files
# MAGIC - health_dynamics_2024.pdf
# MAGIC - health_dynamics_2025.pdf
# MAGIC
# MAGIC ### Priority Staffing Tables
# MAGIC - Table 33: Doctors at rural PHCs
# MAGIC - Table 35: Pharmacists at rural PHCs
# MAGIC - Table 36: Laboratory technicians at rural PHCs
# MAGIC - Table 37: Nursing staff at rural PHCs
# MAGIC - Table 68: Specialists at rural CHCs
# MAGIC
# MAGIC ### Important Metrics
# MAGIC - Required staff
# MAGIC - Sanctioned staff
# MAGIC - Staff in position
# MAGIC - Vacancies
# MAGIC - Shortfall
# MAGIC
# MAGIC ### Business Rules
# MAGIC Vacancy = max(Sanctioned - In Position, 0)
# MAGIC
# MAGIC Shortfall = max(Required - In Position, 0)
# MAGIC
# MAGIC ### Data Granularity
# MAGIC State-level staffing statistics.
# MAGIC
# MAGIC District-level staffing data is not yet verified.
# MAGIC
# MAGIC ### Planned Silver Table
# MAGIC medigap.silver.fact_medical_staffing
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Medical workforce data
# MAGIC - Staffing shortage analysis
# MAGIC - Vacancy and shortfall calculations
# MAGIC - Data granularity
# MAGIC - Standardized fact table design
# MAGIC
# MAGIC ### Status
# MAGIC Staffing sources and relevant tables identified.
# MAGIC Data extraction and validation are pending.
# MAGIC

# COMMAND ----------

import pandas as pd

metadata = pd.DataFrame({
    "dataset": ["Districts", "Population", "Infrastructure",
                "Staffing", "Services", "Standards"],
    "source": ["LGD", "Census India", "MoHFW",
               "MoHFW", "HMIS", "IPHS"],
    "period": ["2026", "2011", "2023-25",
               "2023-25", "2017-20", "2022"],
    "format": ["Excel", "Excel", "PDF", "PDF", "ZIP", "PDF"]
})

display(metadata)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 7 - Raw Data Organization and Metadata
# MAGIC
# MAGIC ### Tasks Performed
# MAGIC - Organized government source datasets
# MAGIC - Standardized file names
# MAGIC - Created source metadata using Pandas
# MAGIC - Documented reporting periods and file formats
# MAGIC
# MAGIC ### Expected Raw Data Inventory
# MAGIC - Excel files: 2
# MAGIC - PDF files: 6
# MAGIC - ZIP files: 3
# MAGIC - Total files: 11
# MAGIC
# MAGIC ### Business Rules
# MAGIC - Preserve original raw data
# MAGIC - Maintain source traceability
# MAGIC - Do not modify original file contents
# MAGIC - Respect different reporting periods
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Metadata management
# MAGIC - Raw data organization
# MAGIC - Data lineage
# MAGIC - Data governance
# MAGIC - Reproducibility
# MAGIC

# COMMAND ----------

path = "/Volumes/medigap/bronze/raw_files/"
display(dbutils.fs.ls(path))

# COMMAND ----------

files = dbutils.fs.ls(path)
print(len(files))

# COMMAND ----------

print(round(sum(f.size for f in files)/1024**2, 2), "MB")

# COMMAND ----------

[f.name for f in files if f.size == 0]

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 8 - Raw Data Upload
# MAGIC
# MAGIC ### Storage Platform
# MAGIC Databricks Unity Catalog Volume
# MAGIC
# MAGIC ### Volume Details
# MAGIC - Catalog: medigap
# MAGIC - Schema: bronze
# MAGIC - Volume: raw_files
# MAGIC
# MAGIC ### Storage Path
# MAGIC /Volumes/medigap/bronze/raw_files/
# MAGIC
# MAGIC ### Expected Data Inventory
# MAGIC - Excel files: 2
# MAGIC - PDF files: 6
# MAGIC - ZIP files: 3
# MAGIC - Total files: 11
# MAGIC
# MAGIC ### Validation
# MAGIC - File listing
# MAGIC - File count verification
# MAGIC - Total storage size
# MAGIC - Empty file detection
# MAGIC
# MAGIC ### Business Rules
# MAGIC - Preserve original source files
# MAGIC - Do not clean raw files
# MAGIC - Do not extract ZIP files yet
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Unity Catalog Volumes
# MAGIC - Cloud file storage
# MAGIC - Databricks filesystem utilities
# MAGIC - Raw data ingestion
# MAGIC - Basic file validation
# MAGIC

# COMMAND ----------

import pandas as pd
import os
import zipfile

# COMMAND ----------

path = "/Volumes/medigap/bronze/raw_files/"

# COMMAND ----------

print(len(os.listdir(path)))

pd.Series([f.split(".")[-1] for f in os.listdir(path)]).value_counts()

# COMMAND ----------

# MAGIC %pip install openpyxl

# COMMAND ----------

districts = pd.read_excel(path+"districts.xlsx", header=1)

display(districts.head())
print(districts.shape)

# COMMAND ----------

population = pd.read_excel(path+"population_2011.xlsx")

display(population.head())
print(population.shape)

# COMMAND ----------

import zipfile

for f in os.listdir(path):
    if f.endswith(".zip"):
        with zipfile.ZipFile(path+f) as z:
            print(f, len(z.namelist()), z.testzip())

# COMMAND ----------

# MAGIC %pip install pypdf

# COMMAND ----------

from pypdf import PdfReader

for f in os.listdir(path):
    if f.endswith(".pdf"):
        print(f, len(PdfReader(path+f).pages))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 9 - Initial Data Validation
# MAGIC
# MAGIC ### Tasks Performed
# MAGIC - Verified raw file count and formats
# MAGIC - Inspected district and population datasets
# MAGIC - Checked missing values and duplicate keys
# MAGIC - Validated HMIS ZIP archives
# MAGIC - Checked PDF readability
# MAGIC
# MAGIC ### Libraries Used
# MAGIC - Pandas
# MAGIC - OS
# MAGIC - Zipfile
# MAGIC - PyPDF
# MAGIC
# MAGIC ### Learning Outcomes
# MAGIC - Data validation
# MAGIC - File integrity
# MAGIC - Missing value detection
# MAGIC - Duplicate detection
# MAGIC - Archive inspection
# MAGIC
# MAGIC ### Business Rules
# MAGIC - Preserve original raw files
# MAGIC - Do not perform data cleaning yet
# MAGIC - Do not remove missing values

# COMMAND ----------

# MAGIC %md
# MAGIC # Day 2 - Data Acquisition and Initial Validation
# MAGIC
# MAGIC ## Project
# MAGIC MediGap - District Healthcare Infrastructure
# MAGIC and Resource Inequality Platform
# MAGIC
# MAGIC ## Objective
# MAGIC Collect official government healthcare datasets,
# MAGIC organize raw files, upload them to Databricks
# MAGIC and perform initial data validation.
# MAGIC
# MAGIC ## Official Data Sources
# MAGIC - Local Government Directory (LGD)
# MAGIC - Census of India
# MAGIC - Ministry of Health and Family Welfare (MoHFW)
# MAGIC - Health Management Information System (HMIS)
# MAGIC - Indian Public Health Standards (IPHS)
# MAGIC
# MAGIC ## Raw Datasets
# MAGIC - districts.xlsx
# MAGIC - population_2011.xlsx
# MAGIC - health_dynamics_2024.pdf
# MAGIC - health_dynamics_2025.pdf
# MAGIC - hmis_services_2018.zip
# MAGIC - hmis_services_2019.zip
# MAGIC - hmis_services_2020.zip
# MAGIC - iphs_2022_dh_sdh.pdf
# MAGIC - iphs_2022_chc.pdf
# MAGIC - iphs_2022_phc.pdf
# MAGIC - iphs_2022_shc.pdf
# MAGIC
# MAGIC ## Storage Architecture
# MAGIC - Catalog: medigap
# MAGIC - Schema: bronze
# MAGIC - Volume: raw_files
# MAGIC - Path: /Volumes/medigap/bronze/raw_files/
# MAGIC
# MAGIC ## Tasks Completed
# MAGIC 1. Identified official government data sources
# MAGIC 2. Acquired district master data
# MAGIC 3. Acquired population data
# MAGIC 4. Acquired healthcare infrastructure reports
# MAGIC 5. Identified medical staffing data
# MAGIC 6. Acquired HMIS and IPHS datasets
# MAGIC 7. Organized raw files and created metadata
# MAGIC 8. Uploaded datasets to Databricks
# MAGIC 9. Performed initial data validation
# MAGIC 10. Prepared final project documentation
# MAGIC
# MAGIC ## Data Validation
# MAGIC - File count and format verification
# MAGIC - File size verification
# MAGIC - Empty file detection
# MAGIC - Excel readability
# MAGIC - Missing value detection
# MAGIC - Duplicate district code detection
# MAGIC - ZIP archive integrity
# MAGIC - PDF readability and page counts
# MAGIC
# MAGIC ## Technologies Used
# MAGIC - Python
# MAGIC - Pandas
# MAGIC - OS
# MAGIC - Zipfile
# MAGIC - Openpyxl
# MAGIC - PyPDF
# MAGIC - Databricks
# MAGIC - Unity Catalog
# MAGIC - DBUtils
# MAGIC - GitHub
# MAGIC
# MAGIC ## Data Challenges
# MAGIC - Different reporting periods
# MAGIC - Historical population data
# MAGIC - Changing district boundaries
# MAGIC - Different geographical granularities
# MAGIC - PDF-based healthcare tables
# MAGIC - Limited availability of recent HMIS data
# MAGIC - Facility-specific IPHS standards
# MAGIC
# MAGIC ## Business Rules
# MAGIC - Preserve original raw datasets
# MAGIC - Maintain data lineage
# MAGIC - Do not fabricate missing information
# MAGIC - Do not treat missing values as zero
# MAGIC - Do not compare incompatible reporting periods
# MAGIC - Do not allocate state staffing counts to districts
# MAGIC
# MAGIC ## Learning Outcomes
# MAGIC - Government data acquisition
# MAGIC - Multi-format data handling
# MAGIC - Metadata management
# MAGIC - Cloud file storage
# MAGIC - Initial data validation
# MAGIC - File integrity checking
# MAGIC - Dependency management
# MAGIC - Data governance
# MAGIC
# MAGIC ## Final Outcome
# MAGIC 11 raw government source files acquired and uploaded.
# MAGIC Initial validation performed.
# MAGIC Datasets ready for detailed inspection and modeling.
# MAGIC
# MAGIC ## Next Phase
# MAGIC Day 3 - Data Modeling and Schema Design
# MAGIC

# COMMAND ----------


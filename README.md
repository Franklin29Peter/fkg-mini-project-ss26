<<<<<<< HEAD
# Knowledge Graph Fact Checking using Random Forest

> Master's Mini-Project for the **Knowledge Graphs** course at **Paderborn University**

---

## Project Overview

This project implements a **Knowledge Graph Fact Checking** system using **Semantic Web technologies** and **Machine Learning**.

The objective is to predict the truthfulness of RDF statements contained in a Knowledge Graph. Given a fact represented as an RDF Statement, the system assigns a probability between **0.0** (false) and **1.0** (true). The predicted truth values are exported in the required `result.ttl` format for evaluation using the **GERBIL** benchmarking platform.

The project combines RDF parsing, graph-based feature engineering, and a Random Forest classifier to build a complete fact-checking pipeline.

---

## Assignment Objective

According to the Knowledge Graphs mini-project specification, the objective is to build a fact-checking engine that predicts the veracity of RDF statements with respect to a knowledge graph. The final system should:

- Parse RDF statements from Knowledge Graphs.
- Learn from labelled training data.
- Predict truth values for unseen statements.
- Generate a `result.ttl` file.
- Evaluate the generated results using GERBIL.

The project requirements include:

- ROC AUC greater than **60%**
- Documented source code
- A clear README with execution instructions
- Reproducible implementation

---

# Final Results

The final implementation achieved the following validation performance:

| Metric | Score |
|---------|-------:|
| Accuracy | **0.6316** |
| Precision | **0.6549** |
| Recall | **0.6889** |
| F1-score | **0.6715** |
| ROC AUC | **0.7121** |

The achieved ROC AUC exceeds the required threshold for the mini-project.

---

# Project Workflow

The complete pipeline implemented in this project is shown below.

```
                     RDF Knowledge Graph (.nt)
                               │
                               ▼
                        RDF Parsing (rdflib)
                               │
                               ▼
                  RDF Statement Extraction
                               │
                               ▼
                 Exploratory Data Analysis (EDA)
                               │
                               ▼
                  RDF Feature Extraction
                               │
                               ▼
                 Graph Feature Extraction
                               │
                               ▼
                    Feature Engineering
                               │
                               ▼
                     Data Preprocessing
                               │
                               ▼
                Random Forest Classifier
                               │
                               ▼
               Hyperparameter Optimization
                     (GridSearchCV)
                               │
                               ▼
                     Truth Probability
                          (0.0 – 1.0)
                               │
                               ▼
                    prediction.csv
                               │
                               ▼
                     result.ttl
                               │
                               ▼
                    GERBIL Evaluation
```

---

# Project Structure

```
MiniProject/

│
├── data/
│   │
│   ├── raw/
│   │   ├── KG-2022-train.nt
│   │   └── KG-2022-test.nt
│   │
│   └── processed/
│       ├── train_dataframe.csv
│       └── test_dataframe.csv
│
├── models/
│   └── random_forest.pkl
│
├── notebooks/
│   ├── 01_Data_Loading.ipynb
│   ├── 02_EDA.ipynb
│   ├── 03_Feature_Engineering.ipynb
│   ├── 04_Model_Training.ipynb
│   ├── 05_Prediction.ipynb
│   └── 06_Result_Generation.ipynb
│
├── outputs/
│   ├── train_features.csv
│   ├── test_features.csv
│   ├── prediction.csv
│   ├── result.ttl
│   └── figures/
│
├── src/
│   ├── config.py
│   ├── parser.py
│   ├── rdf_features.py
│   ├── graph_features.py
│   ├── feature_pipeline.py
│   ├── preprocessing.py
│   ├── train_model.py
│   ├── predict.py
│   ├── ttl_writer.py
│   ├── evaluation.py
│   ├── sparql_features.py
│   └── utils.py
│
├── report/
│
├── requirements.txt
│
└── README.md
```

---

# Technologies Used

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python 3.11 |
| RDF Processing | RDFLib |
| Data Processing | Pandas, NumPy |
| Graph Analysis | NetworkX |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Visualization | Matplotlib |
| Development Environment | Jupyter Notebook, VS Code |
| Evaluation | GERBIL |


# Installation

## Prerequisites

Before running the project, ensure that the following software is installed:

- Python 3.11 or later
- Anaconda or Miniconda
- Git (optional)
- Visual Studio Code or Jupyter Notebook

---

# Clone the Repository

```bash
git clone <repository-url>
cd MiniProject
```

If you received the project as a ZIP archive, simply extract it and open the project folder.

---

# Create the Conda Environment

Open an Anaconda Prompt and execute:

```bash
conda create -n kgfactcheck python=3.11
```

Activate the environment:

```bash
conda activate kgfactcheck
```

---

# Install Dependencies

Install all required Python libraries:

```bash
pip install -r requirements.txt
```

or install them manually:

```bash
pip install pandas numpy rdflib networkx scikit-learn matplotlib joblib notebook
```

---

# Required Python Packages

The project uses the following libraries:

| Library | Purpose |
|----------|----------|
| pandas | Data manipulation |
| numpy | Numerical computation |
| rdflib | RDF parsing |
| networkx | Graph analysis |
| scikit-learn | Machine learning |
| matplotlib | Visualization |
| joblib | Saving/loading models |
| notebook | Running Jupyter notebooks |

---

# Input Files

Place the provided Knowledge Graph datasets inside:

```
data/
└── raw/
    ├── KG-2022-train.nt
    └── KG-2022-test.nt
```

No additional preprocessing of the RDF files is required.

---

# Running the Project

The notebooks should be executed **in the following order**.

---

## Notebook 1 – Data Loading

```
01_Data_Loading.ipynb
```

### Purpose

- Load RDF Knowledge Graphs
- Parse RDF statements
- Generate training DataFrame
- Generate test DataFrame
- Save processed CSV files

### Output

```
data/processed/

train_dataframe.csv

test_dataframe.csv
```

---

## Notebook 2 – Exploratory Data Analysis

```
02_EDA.ipynb
```

### Purpose

- Analyze RDF graph statistics
- Visualize class distribution
- Analyze predicate frequencies
- Explore graph structure
- Inspect node connectivity

This notebook is used only for understanding the dataset and does not modify any files.

---

## Notebook 3 – Feature Engineering

```
03_Feature_Engineering.ipynb
```

### Purpose

- Extract RDF-based features
- Extract graph-based features
- Build feature pipeline
- Prepare machine learning features
- Save feature matrices

### Output

```
outputs/

train_features.csv

test_features.csv
```

---

## Notebook 4 – Model Training

```
04_Model_Training.ipynb
```

### Purpose

- Load training features
- Train Random Forest classifier
- Perform hyperparameter optimization using GridSearchCV
- Evaluate the trained model
- Save the trained model

### Output

```
models/

random_forest.pkl
```

---

## Notebook 5 – Prediction

```
05_Prediction.ipynb
```

### Purpose

- Load trained Random Forest model
- Load test feature matrix
- Predict truth probabilities
- Generate prediction file

### Output

```
outputs/

prediction.csv
```

---

## Notebook 6 – Result Generation

```
06_Result_Generation.ipynb
```

### Purpose

- Convert predictions into RDF format
- Generate the final submission file
- Verify output integrity

### Output

```
outputs/

result.ttl
```

---

# Expected Execution Order

```
01_Data_Loading.ipynb

        ↓

02_EDA.ipynb

        ↓

03_Feature_Engineering.ipynb

        ↓

04_Model_Training.ipynb

        ↓

05_Prediction.ipynb

        ↓

06_Result_Generation.ipynb
```

Running the notebooks in this order reproduces the complete Knowledge Graph Fact Checking pipeline.

---

# Final Output Files

After successfully executing all notebooks, the project generates:

```
data/processed/

train_dataframe.csv

test_dataframe.csv

------------------------------------------------

outputs/

train_features.csv

test_features.csv

prediction.csv

result.ttl

------------------------------------------------

models/

random_forest.pkl
```

These files represent the complete pipeline outputs required for the project.


# Source Code Modules

The project follows a modular software architecture. Each Python module has a dedicated responsibility, making the implementation easier to understand, maintain, and extend.

---

## config.py

This module centralizes all project paths and configuration parameters.

### Responsibilities

- Define dataset locations
- Define output directories
- Store model paths
- Configure random seed
- Centralize project constants

Using a single configuration file makes the project portable and avoids hard-coded file paths throughout the codebase.

---

## parser.py

The parser is responsible for loading RDF Knowledge Graphs and converting them into machine-learning friendly tabular data.

### Responsibilities

- Load RDF graphs using RDFLib
- Parse N-Triples (.nt) files
- Extract RDF statements
- Convert RDF statements into Pandas DataFrames
- Save processed datasets

### Input

```
KG-2022-train.nt
KG-2022-test.nt
```

### Output

```
train_dataframe.csv
test_dataframe.csv
```

---

## rdf_features.py

This module extracts RDF-specific features from each statement.

### Extracted Features

| Feature | Description |
|----------|-------------|
| Subject Frequency | Number of occurrences of the subject |
| Object Frequency | Number of occurrences of the object |
| Predicate Frequency | Number of occurrences of the predicate |
| Subject URI Length | Length of the subject URI |
| Predicate URI Length | Length of the predicate URI |
| Object URI Length | Length of the object URI |
| Subject Is Object | Whether the subject also appears as an object |
| Object Is Subject | Whether the object also appears as a subject |

These features capture statistical information about RDF entities and relationships.

---

## graph_features.py

This module extracts graph-structural features using NetworkX.

### Extracted Features

| Feature | Description |
|----------|-------------|
| Subject Out Degree | Number of outgoing edges from the subject |
| Object In Degree | Number of incoming edges to the object |
| Total Graph Degree | Combined node degree |
| Subject Neighbor Count | Number of neighboring nodes connected to the subject |
| Object Neighbor Count | Number of neighboring nodes connected to the object |

These features describe how entities are connected within the knowledge graph.

---

## feature_pipeline.py

This module combines all feature extraction steps into a single reusable pipeline.

### Pipeline Steps

```
Input DataFrame
        │
        ▼
RDF Feature Extraction
        │
        ▼
Graph Feature Extraction
        │
        ▼
Final Feature Matrix
```

The pipeline ensures that the same feature engineering process is applied consistently to both the training and test datasets.

---

## preprocessing.py

This module prepares the engineered features for machine learning.

### Responsibilities

- Select model features
- Prepare feature matrix (X)
- Prepare target labels (y)
- Perform train-validation split
- Maintain reproducibility using a fixed random state

---

## train_model.py

This module implements the Random Forest training process.

### Responsibilities

- Train Random Forest classifier
- Perform GridSearchCV hyperparameter optimization
- Evaluate model performance
- Compute feature importance
- Save the trained model

### Hyperparameter Optimization

GridSearchCV is used with 5-fold cross-validation to identify the best combination of:

- Number of trees
- Maximum tree depth
- Minimum samples per split
- Minimum samples per leaf

The optimization metric is **ROC AUC**.

---

## predict.py

This module loads the trained Random Forest model and predicts truth probabilities for unseen RDF statements.

### Responsibilities

- Load trained model
- Predict labels
- Predict probabilities
- Generate prediction DataFrame

### Output

```
prediction.csv
```

---

## ttl_writer.py

This module converts prediction probabilities into RDF format compatible with GERBIL.

### Responsibilities

- Read prediction results
- Write RDF triples
- Generate the final `result.ttl` submission file

Each RDF statement is written in the required format:

```ttl
<statementURI>
    <hasTruthValue>
        "probability"^^xsd:double .
```

---

## evaluation.py

This module is reserved for additional evaluation utilities and future extensions.

Possible future improvements include:

- Precision-Recall curves
- ROC visualization
- Additional evaluation metrics
- Comparison of multiple classifiers

---

## sparql_features.py

This module is included as a placeholder for future work involving SPARQL-based feature extraction.

Potential future features include:

- SPARQL ASK queries
- Predicate path analysis
- Entity neighborhood queries
- Knowledge graph reasoning features

Although not used in the current implementation, it reflects the modular design of the project and supports future extensions.

---

## utils.py

This module is reserved for helper functions that may be shared across multiple components of the project.

Keeping utility functions in a separate module improves code organization and reduces duplication.

---

# Feature Engineering

Feature engineering is the core component of this project.

Rather than using raw RDF statements directly, the system transforms each statement into a numerical feature vector suitable for machine learning.

The implemented feature engineering process combines statistical RDF features with graph-structural features.

### RDF Features

These describe the frequency and characteristics of RDF entities and predicates.

Examples include:

- Subject frequency
- Predicate frequency
- URI lengths
- Entity reuse across the graph

### Graph Features

These describe how entities are connected within the Knowledge Graph.

Examples include:

- Node degree
- Neighbor count
- Connectivity statistics

The combination of RDF and graph features provides richer information to the classifier than raw triples alone.

---

# Machine Learning Model

The project uses a **Random Forest Classifier**.

Random Forest was selected because it:

- Handles heterogeneous numerical features effectively.
- Is robust to overfitting.
- Provides feature importance scores.
- Performs well on structured tabular datasets.
- Requires relatively little feature scaling.

To improve performance, the model is optimized using **GridSearchCV** with 5-fold cross-validation.

The best-performing model is then used to predict truth probabilities for unseen RDF statements.

# Experimental Results

The final Random Forest model was evaluated using a validation dataset obtained from the training data.

## Final Performance

| Metric | Score |
|---------|-------:|
| Accuracy | **0.6316** |
| Precision | **0.6549** |
| Recall | **0.6889** |
| F1-Score | **0.6715** |
| ROC AUC | **0.7121** |

The achieved ROC AUC exceeds the minimum requirement of **0.60** specified for the mini-project.

---

# Best Hyperparameters

The Random Forest classifier was optimized using **GridSearchCV** with 5-fold cross-validation.

The best-performing configuration was:

| Hyperparameter | Value |
|----------------|------:|
| Number of Trees (`n_estimators`) | 300 |
| Maximum Depth (`max_depth`) | 10 |
| Minimum Samples Split | 5 |
| Minimum Samples Leaf | 2 |

The optimization objective was **ROC AUC**, which is also the official evaluation metric used by GERBIL.

---

# Feature Importance

Random Forest provides feature importance values that help explain which engineered features contributed most to the predictions.

The most influential features in the final model were:

1. Subject URI Length
2. Object URI Length
3. Predicate Frequency
4. Subject Frequency
5. Object Frequency
6. Total Graph Degree
7. Predicate URI Length

These results indicate that both structural graph properties and RDF-specific statistics contribute to fact-checking performance.

---

# Output Files

After executing the complete pipeline, the following files are generated automatically.

| File | Description |
|------|-------------|
| `train_dataframe.csv` | Parsed training RDF statements |
| `test_dataframe.csv` | Parsed test RDF statements |
| `train_features.csv` | Engineered training features |
| `test_features.csv` | Engineered test features |
| `random_forest.pkl` | Trained Random Forest model |
| `prediction.csv` | Predicted truth probabilities |
| `result.ttl` | Final GERBIL submission file |

---

# GERBIL Evaluation

The final output of the project is the `result.ttl` file.

Each RDF statement is represented as:

```ttl
<Fact-URI>
<http://swc2017.aksw.org/hasTruthValue>
"0.812345"^^<http://www.w3.org/2001/XMLSchema#double> .
```

The generated file can be uploaded directly to the GERBIL Fact Checking benchmark for evaluation.

The official evaluation metric is **ROC AUC**, where higher values indicate better discrimination between true and false facts.

---

# Limitations

The current implementation focuses on machine learning using statistical RDF features and graph-based structural features.

Some limitations include:

- No semantic reasoning over RDF graphs.
- No ontology-based inference.
- No embedding-based representation learning.
- No Graph Neural Network models.
- Limited to the provided Knowledge Graph dataset.

Despite these limitations, the implementation provides a modular and reproducible baseline for Knowledge Graph Fact Checking.

---

# Future Work

Several improvements could further enhance the system.

### Knowledge Graph Embeddings

- RDF2Vec
- TransE
- DistMult
- ComplEx

### Advanced Machine Learning

- XGBoost
- LightGBM
- CatBoost

### Graph Neural Networks

- Graph Convolutional Networks (GCN)
- GraphSAGE
- Relational Graph Convolutional Networks (R-GCN)

### Semantic Features

Future versions could incorporate semantic information obtained through SPARQL queries and ontology reasoning, combining statistical learning with richer knowledge graph semantics.

---

# Reproducibility

To reproduce the complete project:

1. Clone or download the repository.
2. Create the Conda environment.
3. Install all required dependencies.
4. Place the provided RDF datasets inside `data/raw/`.
5. Execute the notebooks in the following order:

```
01_Data_Loading.ipynb

↓

02_EDA.ipynb

↓

03_Feature_Engineering.ipynb

↓

04_Model_Training.ipynb

↓

05_Prediction.ipynb

↓

06_Result_Generation.ipynb
```

The final output will be generated automatically as:

```
outputs/result.ttl
```

---

# Repository Overview

The project follows a modular architecture with clear separation between:

- Data loading
- Exploratory analysis
- Feature engineering
- Model training
- Prediction
- Result generation

This organization improves readability, maintainability, and reproducibility.

---

# Acknowledgements

This project was developed as part of the **Knowledge Graphs** course at **Paderborn University**.

The implementation combines Semantic Web technologies and Machine Learning techniques to address the Knowledge Graph Fact Checking task specified in the course mini-project.

---

# Author

**Franklin Peter Gara**

Master's Student

Paderborn University

---

# License

This repository was developed for educational purposes as part of a university mini-project.

---

# Contact

For questions regarding this implementation, please contact the repository author.

---

# References

- RDFLib Documentation: https://rdflib.readthedocs.io/
- Scikit-learn Documentation: https://scikit-learn.org/
- NetworkX Documentation: https://networkx.org/
- GERBIL Benchmark: http://gerbil-kbc.aksw.org/
- DBpedia: https://www.dbpedia.org/

---

## Final Remarks

This project demonstrates a complete machine learning pipeline for **Knowledge Graph Fact Checking**, beginning with RDF statement parsing and ending with the generation of a GERBIL-compatible `result.ttl` file.

The implementation emphasizes:

- Modular software design
- Reproducible experimentation
- RDF and graph-based feature engineering
- Hyperparameter optimization
- Standard machine learning evaluation
- Automatic generation of benchmark-compatible outputs

The project provides a solid baseline implementation and can serve as a foundation for future research involving semantic reasoning, knowledge graph embeddings, and graph neural networks.
=======
# MiniProject



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

* [Create](https://docs.gitlab.com/user/project/repository/web_editor/#create-a-file) or [upload](https://docs.gitlab.com/user/project/repository/web_editor/#upload-a-file) files
* [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://git.cs.uni-paderborn.de/peter29/miniproject.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

* [Set up project integrations](https://git.cs.uni-paderborn.de/peter29/miniproject/-/settings/integrations)

## Collaborate with your team

* [Invite team members and collaborators](https://docs.gitlab.com/user/project/members/)
* [Create a new merge request](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests/)
* [Automatically close issues from merge requests](https://docs.gitlab.com/user/project/issues/managing_issues/#closing-issues-automatically)
* [Enable merge request approvals](https://docs.gitlab.com/user/project/merge_requests/approvals/)
* [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

* [Get started with GitLab CI/CD](https://docs.gitlab.com/ci/quick_start/)
* [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/user/application_security/sast/)
* [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/topics/autodevops/requirements/)
* [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/user/clusters/agent/)
* [Set up protected environments](https://docs.gitlab.com/ci/environments/protected_environments/)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
>>>>>>> 2720ae32912916273e4036ad1f7b5aad9165f792

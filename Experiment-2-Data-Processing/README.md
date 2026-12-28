Experiment 2 – Data Processing and Cleaning

Objective

To perform data preprocessing and transformation techniques on a real-world dataset and apply Bayes’ theorem and Naive Bayes classification.

Dataset

* Dataset: Student Performance Dataset
* Source: UCI Machine Learning Repository
* File used: student-por.csv
* Records: 649
* Features: 33

Data Processing Techniques

1. Data Cleaning: Checked missing values, handled missing data where applicable, and removed duplicate records.
2. Label Encoding: Converted categorical variables into numerical labels.
3. One-Hot Encoding: Represented categorical variables using binary columns.
4. Normalization: Scaled numerical values between 0 and 1.
5. Standardization: Transformed numerical features using their mean and standard deviation.

Probability and Classification

* Applied Bayes’ theorem to estimate the probability of a student passing based on study time.
* Implemented a Gaussian Naive Bayes classifier.
* Evaluated predictions using accuracy, classification report, and confusion matrix.

Tools and Libraries

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Jupyter Notebook

Project Structure

* dataset/ – Original and cleaned datasets.
* notebooks/ – Experiment implementation.
* outputs/ – Generated processed datasets and predictions.

How to Run

1. Install the required libraries.
2. Open notebooks/experiment2.ipynb.
3. Run all cells sequentially.
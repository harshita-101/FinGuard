# FinGuard - Exploratory Data Analysis

## 1. Dataset Overview

    ### Dataset Description

    FinGuard uses the PaySim synthetic financial transaction dataset to
    analyse transaction behaviour and identify fraudulent activities.

    The dataset contains 6,362,620 transactions and 11 features.

    ### Dataset Dimensions

    | Metric | Value |
    |---|---:|
    | Total Transactions | 6,362,620 |
    | Total Features | 11 |
    | Memory Usage | 534 MB |
    | Fraud Transactions | 8,213 |
    | Legitimate Transactions | 6,354,407 |

    ### Feature Description

    | Feature | Description |
    |---|---|
    | step | Simulation time step |
    | type | Transaction type |
    | amount | Transaction amount |
    | nameOrig | Sender account ID |
    | oldbalanceOrg | Sender balance before transaction |
    | newbalanceOrig | Sender balance after transaction |
    | nameDest | Receiver account ID |
    | oldbalanceDest | Receiver balance before transaction |
    | newbalanceDest | Receiver balance after transaction |
    | isFraud | Fraud transaction indicator |
    | isFlaggedFraud | Existing system fraud flag |

    ### Objective

    The objective is to understand transaction behaviour,
    analyse fraud patterns, identify financial risk indicators,
    and extract meaningful business insights.

## 2. Data Quality Analysis

    ### Data Quality Checks

    The dataset was checked for missing values, duplicate records,
    and data type consistency.

    | Check | Result |
    |---|---:|
    | Total Records | 6,362,620 |
    | Missing Values | 0 |
    | Duplicate Records | 0 |
    | Total Columns | 11 |

    ### Findings

    - No missing values were found in any column.
    - No duplicate records were identified.
    - The dataset contains numerical and categorical features.
    - The dataset is structurally complete for further analysis.

    ### Data Quality Conclusion

    The dataset does not contain missing values or duplicate records.
    Therefore, no missing-value imputation or duplicate removal
    was required during the initial data quality assessment.

## 3. Transaction Type Analysis

    ### Transaction Type Distribution

    The dataset contains five types of financial transactions.

    | Transaction Type | Number of Transactions |
    |---|---:|
    | CASH_OUT | 2,237,500 |
    | PAYMENT | 2,151,495 |
    | CASH_IN | 1,399,284 |
    | TRANSFER | 532,909 |
    | DEBIT | 41,432 |

    ### Key Findings

    - CASH_OUT is the most frequent transaction type.
    - PAYMENT is the second most frequent transaction type.
    - DEBIT transactions have the lowest frequency.
    - CASH_OUT and PAYMENT together represent a major share of all transactions.

    ### Business Insight

    Transaction types do not contribute equally to overall transaction
    volume. CASH_OUT and TRANSFER deserve particular attention in
    fraud analysis because fraudulent transactions in this dataset
    were observed in these two categories.

## 4. Fraud Distribution Analysis

    ### Fraud vs Legitimate Transactions

    The dataset contains both fraudulent and legitimate transactions.

    | Transaction Category | Count |
    |---|---:|
    | Legitimate Transactions | 6,354,407 |
    | Fraudulent Transactions | 8,213 |
    | Total Transactions | 6,362,620 |

    ### Fraud Percentage

    - Fraud Transaction Rate: 0.1291%
    - Legitimate Transaction Rate: 99.8709%

    ### Fraud by Transaction Type

    | Transaction Type | Fraud Count |
    |---|---:|
    | CASH_OUT | 4,116 |
    | TRANSFER | 4,097 |

    ### Key Findings

    - Fraudulent transactions represent a very small portion of the dataset.
    - Fraud is highly imbalanced compared to legitimate transactions.
    - Fraudulent transactions occur in CASH_OUT and TRANSFER categories.
    - CASH_OUT has the highest fraud count, slightly above TRANSFER.

    ### Business Insight

    The severe class imbalance makes fraud detection challenging.
    A model that predicts every transaction as legitimate could still
    achieve high accuracy while failing to detect fraud.

    Therefore, fraud detection should focus on metrics such as
    precision, recall, and F1-score rather than accuracy alone.

## 5. Financial Impact Analysis

    ### Financial Impact of Fraudulent Transactions

    Financial impact was analysed using the transaction amount
    of fraudulent and legitimate transactions.

    | Metric | Value |
    |---|---:|
    | Total Fraudulent Amount | 12,056,415,427.84 |
    | Average Fraud Transaction Amount | 1,467,967.30 |
    | Average Legitimate Transaction Amount | 178,197 |
    | Maximum Fraud Transaction Amount | 10,000,000 |
    | Median Fraud Transaction Amount | 441,423.40 |

    ### Key Findings

    - The average fraudulent transaction amount is significantly higher
    than the average legitimate transaction amount.
    - The total amount involved in fraudulent transactions is substantial.
    - Fraud transaction amounts show considerable variation.
    - The maximum fraudulent transaction amount is 10,000,000.

    ### Business Insight

    Although fraudulent transactions represent only a small percentage
    of total transactions, they involve a significant financial amount.

    Financial institutions should therefore monitor both the frequency
    and monetary value of suspicious transactions.

## 6. Balance Discrepancy Analysis

    ### Balance Discrepancy Analysis

    Balance discrepancies were calculated to identify differences
    between expected and actual account balances after transactions.

    Two new features were created:

    **1. Sender Balance Error**

    errorBalanceOrig = oldbalanceOrg - amount - newbalanceOrig

    **2. Receiver Balance Error**

    errorBalanceDest = oldbalanceDest + amount - newbalanceDest

    ### Key Findings

    - Sender balance discrepancies were observed in the dataset.
    - For fraudulent transactions, the average sender balance error
    was approximately -10,692.33.
    - The median sender balance error for fraudulent transactions was 0.
    - Fraudulent transactions showed an average receiver balance error
    of approximately 732,509.30.
    - Receiver balance discrepancies varied considerably across
    fraudulent transactions.

    ### Business Insight

    Balance discrepancies can act as useful indicators of unusual
    transaction behaviour.

    Combining sender and receiver balance errors with transaction
    amount and transaction type may help identify potentially
    suspicious financial activities.

## 7. Account-Level Risk Analysis

    ### Account-Level Risk Analysis

    Account-level transaction behaviour was analysed to identify
    potentially unusual patterns associated with sender accounts.

    Transaction frequency and fraudulent transaction counts
    were examined at the sender account level.

    ### Key Findings

    - Sender accounts were grouped to examine transaction frequency.
    - High-frequency activity was defined as more than one transaction
    by the same sender during the same simulation step.
    - The high-frequency group contained 94 transactions
    from 47 sender accounts.
    - No fraudulent transactions were observed in this group.

    ### Business Insight

    Transaction frequency can be considered as one of the risk
    indicators in fraud monitoring.

    However, the observed high-frequency group was small.
    Therefore, this result alone is not sufficient to conclude
    that frequent transactions are unrelated to fraud.

## 8. Existing Fraud Monitoring System Evaluation

    ### Existing Fraud Monitoring System

    The dataset contains an existing fraud indicator named
    isFlaggedFraud.

    Its performance was evaluated by comparing the system's
    fraud flags with the actual fraud labels (isFraud).

    ### Key Findings

    - The existing system detected only a small fraction
    of actual fraudulent transactions.
    - It failed to flag 8,197 fraudulent transactions.
    - The detection recall was approximately 0.195%.
    - The high overall accuracy is influenced by the severe
    class imbalance in the dataset.

    ### Business Insight

    The existing fraud monitoring indicator has limited fraud
    detection coverage.

    A better fraud detection approach should focus on improving
    fraud recall while maintaining acceptable precision.

    Accuracy alone is not a reliable measure of fraud detection
    performance.

## 9. Key Business Insights

    ### Key Business Insights

    1. **Transaction Distribution:** CASH_OUT and PAYMENT are the
    most frequent transaction types.

    2. **Fraud Concentration:** Fraudulent transactions were observed
    in CASH_OUT and TRANSFER categories.

    3. **Class Imbalance:** Fraud represents approximately 0.1291%
    of all transactions, making fraud detection challenging.

    4. **Financial Impact:** The average fraudulent transaction amount
    is significantly higher than the average legitimate amount.

    5. **Balance Discrepancies:** Sender and receiver balance errors
    can provide useful indicators of unusual transaction behaviour.

    6. **Account-Level Behaviour:** Transaction frequency can be
    explored as a potential risk indicator, but further analysis
    is required.

    7. **Existing Monitoring Limitations:** The existing fraud flag
    detected only approximately 0.195% of actual fraud cases.

    ### Overall Conclusion

    The exploratory analysis highlights important patterns in
    fraudulent financial transactions.

    Transaction type, transaction amount, account behaviour,
    and balance discrepancies can be useful features for
    identifying suspicious activities.

    The findings provide a foundation for developing a more
    effective fraud detection approach using machine learning.
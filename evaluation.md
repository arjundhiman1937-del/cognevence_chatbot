# Evaluation

- 6-fold cross-validation accuracy: **54.4%** (226 patterns)

## Development queries (used while tuning)

- In-scope correct: **30/34**
- Out-of-scope rejected: **5/6**

Mistakes:

- "i will see you tomorrow": expected goodbye, got fallback
- "do you have web development training": expected courses, got mode
- "how much is the data science course": expected fees, got courses
- "what will it cost me": expected fees, got fallback
- "sing a song for me": expected fallback, got scholarship

## Final queries (scored after tuning)

- In-scope correct: **14/17**
- Out-of-scope rejected: **5/7**

Mistakes:

- "hiya": expected greeting, got fallback
- "what is the length of the data science program": expected duration, got courses
- "is there any offline centre": expected mode, got scholarship
- "suggest a good recipe for dinner": expected fallback, got greeting
- "call my mother": expected fallback, got refund

## Cross-validation report

```
              precision    recall  f1-score   support

   admission       0.42      0.67      0.52        12
bot_identity       0.69      0.75      0.72        12
 certificate       1.00      0.92      0.96        12
     contact       0.33      0.17      0.22        12
     courses       0.40      0.67      0.50        12
    duration       0.50      0.50      0.50        12
 eligibility       0.43      0.25      0.32        12
        fees       0.22      0.33      0.27        12
     goodbye       0.80      0.67      0.73        12
    greeting       0.82      0.75      0.78        12
        mode       0.42      0.42      0.42        12
out_of_scope       0.26      0.32      0.29        22
     payment       0.58      0.58      0.58        12
   placement       0.71      0.42      0.53        12
      refund       0.67      0.50      0.57        12
    schedule       0.73      0.67      0.70        12
 scholarship       0.78      0.58      0.67        12
      thanks       0.83      0.83      0.83        12

    accuracy                           0.54       226
   macro avg       0.59      0.55      0.56       226
weighted avg       0.57      0.54      0.55       226

```

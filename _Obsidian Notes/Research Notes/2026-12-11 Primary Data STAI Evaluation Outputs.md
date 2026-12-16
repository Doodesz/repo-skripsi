---
tags:
  - skripsi/research-log
  - primary-data
  - model-evaluation
  - stai
date: 2026-12-11
aliases:
  - Primary Data STAI Evaluation Outputs
  - 6a Evaluation Output Record
---

# Primary-Data STAI Evaluation — Complete Output Record

This note records the tables produced by `Scripts/6th try/primary_data_processing/6a_evaluation.ipynb`. It includes the questionnaire scores, phase/window audit summaries, every model metric and report row, confusion matrices, Scheme B-style macro-subject accuracy, and participant-phase predictions. Full row-level window data and phase boundary metadata remain in the CSV artifacts listed at the end.

**Evaluation scope:** STAI-6 and STAI-20; six saved models; phase-contained 60-second windows; `dionisiuspa` and `risangd` excluded from performance metrics via `EXCLUDED_PARTICIPANTS`; all other phase-contained windows evaluated regardless of `model_ready`.


## Questionnaire scoring by participant (14 scored; 12 evaluated)

| Participant | Excluded | STAI-6 pre | STAI-6 post | STAI-6 delta | STAI-6 class | STAI-20 pre | STAI-20 post | STAI-20 delta | STAI-20 class |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adwa | False | 12 | 12 | 0 | 0 | 42 | 40 | -2 | 0 |
| adwama | False | 14 | 17 | 3 | 1 | 45 | 47 | 2 | 1 |
| ajiw | False | 11 | 10 | -1 | 0 | 36 | 33 | -3 | 0 |
| apadmai | False | 13 | 14 | 1 | 1 | 50 | 45 | -5 | 0 |
| astrid | False | 16 | 15 | -1 | 0 | 50 | 45 | -5 | 0 |
| denindra2 | False | 10 | 17 | 7 | 1 | 38 | 50 | 12 | 1 |
| dionisiuspa | True | 15 | 13 | -2 | 0 | 54 | 45 | -9 | 0 |
| FP_c360cbc2 | False | 12 | 13 | 1 | 1 | 38 | 41 | 3 | 1 |
| harun | False | 9 | 12 | 3 | 1 | 26 | 34 | 8 | 1 |
| herdy | False | 10 | 13 | 3 | 1 | 36 | 44 | 8 | 1 |
| lisbet | False | 12 | 9 | -3 | 0 | 41 | 27 | -14 | 0 |
| peteraw | False | 10 | 17 | 7 | 1 | 39 | 57 | 18 | 1 |
| rakhar | False | 7 | 9 | 2 | 1 | 29 | 31 | 2 | 1 |
| risangd | True | 6 | 11 | 5 | 1 | 20 | 27 | 7 | 1 |


## Post-versus-pre ground-truth class counts (all questionnaire participants)

| Target | Post-vs-pre class | Participants |
| --- | --- | --- |
| STAI-6 | No increase (0) | 5 |
| STAI-6 | Increased (1) | 9 |
| STAI-20 | No increase (0) | 6 |
| STAI-20 | Increased (1) | 8 |


## Selected phase boundaries

| Participant | Time origin (ms) | Selected session start (ms) | P1 start (s) | P1 end (s) | P2 start (s) | P2 end (s) | P3 start (s) | P3 end (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adwa | 1795683141786 | 1795683141786 | 0.192 | 264.661 | 264.661 | 973.186 | 973.186 | 1122.413 |
| adwama | 1795681475622 | 1795681475622 | 0.330 | 164.992 | 164.992 | 1084.738 | 1084.738 | 1302.965 |
| ajiw | 1795686065143 | 1795686092349 | 27.266 | 337.365 | 337.365 | 1193.620 | 1193.620 | 1320.103 |
| apadmai | 1795962955617 | 1795962955617 | 0.346 | 287.063 | 287.063 | 1157.570 | 1157.570 | 1269.878 |
| astrid | 1796471712205 | 1796471712205 | 0.317 | 277.047 | 277.047 | 1057.269 | 1057.269 | 1273.368 |
| denindra2 | 1796720448531 | 1796720448531 | 0.300 | 366.397 | 366.397 | 1185.156 | 1185.156 | 1326.818 |
| dionisiuspa | 1795766878272 | 1795766968336 | 90.140 | 267.109 | 267.109 | 1054.818 | 1054.818 | 1363.347 |
| FP_c360cbc2 | 1795665970087 | 1795665970087 | 0.095 | 304.704 | 304.704 | 1150.065 | 1150.065 | 1303.826 |
| harun | 1796717840431 | 1796717840431 | 0.175 | 260.668 | 260.668 | 1120.966 | 1120.966 | 1250.853 |
| herdy | 1796714692986 | 1796714692986 | 0.325 | 307.637 | 307.637 | 1230.688 | 1230.688 | 1636.304 |
| lisbet | 1795689112148 | 1795689112148 | 0.096 | 499.230 | 499.230 | 1496.147 | 1496.147 | 1734.051 |
| peteraw | 1796311846521 | 1796311846521 | 0.341 | 345.916 | 345.916 | 1269.754 | 1269.754 | 1367.768 |
| rakhar | 1795684396636 | 1795684396636 | 0.093 | 371.190 | 371.190 | 1281.625 | 1281.625 | 1410.782 |
| risangd | 1795769410714 | 1795769410714 | 0.270 | 175.756 | 175.756 | 1095.641 | 1095.641 | 1332.539 |


## Per-participant window filter summary

| Participant | Excluded | Candidates | Phase-contained | Metric windows | Invalid-EDA excluded | Cross-boundary dropped | Outside-phase dropped | Model-ready metric windows | P1 metric windows | P2 metric windows | P3 metric windows |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FP_c360cbc2 | False | 208 | 187 | 187 | 0 | 20 | 1 | 0 | 40 | 131 | 16 |
| adwa | False | 178 | 157 | 157 | 0 | 20 | 1 | 0 | 34 | 108 | 15 |
| adwama | False | 208 | 187 | 187 | 0 | 20 | 1 | 0 | 17 | 143 | 27 |
| ajiw | False | 210 | 185 | 185 | 0 | 20 | 5 | 0 | 42 | 132 | 11 |
| apadmai | False | 202 | 181 | 181 | 0 | 20 | 1 | 0 | 37 | 135 | 9 |
| astrid | False | 202 | 181 | 181 | 0 | 20 | 1 | 0 | 36 | 120 | 25 |
| denindra2 | False | 211 | 190 | 190 | 0 | 20 | 1 | 0 | 51 | 126 | 13 |
| dionisiuspa | True | 218 | 182 | 0 | 182 | 20 | 16 | 0 | 0 | 0 | 0 |
| harun | False | 198 | 177 | 177 | 0 | 20 | 1 | 0 | 33 | 133 | 11 |
| herdy | False | 263 | 242 | 242 | 0 | 20 | 1 | 2 | 41 | 144 | 57 |
| lisbet | False | 278 | 257 | 257 | 0 | 20 | 1 | 0 | 73 | 156 | 28 |
| peteraw | False | 218 | 197 | 197 | 0 | 20 | 1 | 0 | 47 | 144 | 6 |
| rakhar | False | 226 | 205 | 205 | 0 | 20 | 1 | 0 | 51 | 142 | 12 |
| risangd | True | 213 | 192 | 0 | 192 | 20 | 1 | 0 | 0 | 0 | 0 |


## Included windows by phase, truth period, and class

| Target | Phase | Truth period | Class | Windows | Subjects |
| --- | --- | --- | --- | --- | --- |
| STAI-6 | Phase 1 | pre | 0 | 502 | 12 |
| STAI-6 | Phase 2 | post | 0 | 516 | 4 |
| STAI-6 | Phase 2 | post | 1 | 1098 | 8 |
| STAI-6 | Phase 3 | post | 0 | 79 | 4 |
| STAI-6 | Phase 3 | post | 1 | 151 | 8 |
| STAI-20 | Phase 1 | pre | 0 | 502 | 12 |
| STAI-20 | Phase 2 | post | 0 | 651 | 5 |
| STAI-20 | Phase 2 | post | 1 | 963 | 7 |
| STAI-20 | Phase 3 | post | 0 | 88 | 5 |
| STAI-20 | Phase 3 | post | 1 | 142 | 7 |


## Complete model evaluation metrics (all 96 target ? unit ? phase ? model results)

| Target | Unit | Phase | Model | N windows | N subjects | Accuracy | Balanced accuracy | C0 P | C0 R | C0 F1 | C1 P | C1 R | C1 F1 | Macro F1 | Weighted F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STAI-6 | Window-level | All phases | KNN | 2346 | 12 | 0.5324 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5324 | 1.0000 | 0.6949 | 0.3474 | 0.3699 |
| STAI-6 | Participant-phase majority vote | All phases | KNN | 36 | 12 | 0.4444 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.4444 | 1.0000 | 0.6154 | 0.3077 | 0.2735 |
| STAI-6 | Window-level | All phases | LDA | 2346 | 12 | 0.5324 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5324 | 1.0000 | 0.6949 | 0.3474 | 0.3699 |
| STAI-6 | Participant-phase majority vote | All phases | LDA | 36 | 12 | 0.4444 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.4444 | 1.0000 | 0.6154 | 0.3077 | 0.2735 |
| STAI-6 | Window-level | All phases | Random Forest | 2346 | 12 | 0.4638 | 0.4505 | 0.3852 | 0.2461 | 0.3003 | 0.4973 | 0.6549 | 0.5653 | 0.4328 | 0.4414 |
| STAI-6 | Participant-phase majority vote | All phases | Random Forest | 36 | 12 | 0.4444 | 0.4750 | 0.5000 | 0.2000 | 0.2857 | 0.4286 | 0.7500 | 0.5455 | 0.4156 | 0.4012 |
| STAI-6 | Window-level | All phases | SVM (RBF) | 2346 | 12 | 0.4676 | 0.5000 | 0.4676 | 1.0000 | 0.6372 | 0.0000 | 0.0000 | 0.0000 | 0.3186 | 0.2980 |
| STAI-6 | Participant-phase majority vote | All phases | SVM (RBF) | 36 | 12 | 0.5556 | 0.5000 | 0.5556 | 1.0000 | 0.7143 | 0.0000 | 0.0000 | 0.0000 | 0.3571 | 0.3968 |
| STAI-6 | Window-level | All phases | SVM (Linear) | 2346 | 12 | 0.5324 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5324 | 1.0000 | 0.6949 | 0.3474 | 0.3699 |
| STAI-6 | Participant-phase majority vote | All phases | SVM (Linear) | 36 | 12 | 0.4444 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.4444 | 1.0000 | 0.6154 | 0.3077 | 0.2735 |
| STAI-6 | Window-level | All phases | XGBoost | 2346 | 12 | 0.4506 | 0.4578 | 0.4333 | 0.5688 | 0.4919 | 0.4779 | 0.3467 | 0.4019 | 0.4469 | 0.4440 |
| STAI-6 | Participant-phase majority vote | All phases | XGBoost | 36 | 12 | 0.5278 | 0.5125 | 0.5652 | 0.6500 | 0.6047 | 0.4615 | 0.3750 | 0.4138 | 0.5092 | 0.5198 |
| STAI-6 | Window-level | Phase 1 | KNN | 502 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-6 | Participant-phase majority vote | Phase 1 | KNN | 12 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-6 | Window-level | Phase 1 | LDA | 502 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-6 | Participant-phase majority vote | Phase 1 | LDA | 12 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-6 | Window-level | Phase 1 | Random Forest | 502 | 12 | 0.3625 | 0.3625 | 1.0000 | 0.3625 | 0.5322 | 0.0000 | 0.0000 | 0.0000 | 0.2661 | 0.5322 |
| STAI-6 | Participant-phase majority vote | Phase 1 | Random Forest | 12 | 12 | 0.3333 | 0.3333 | 1.0000 | 0.3333 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.2500 | 0.5000 |
| STAI-6 | Window-level | Phase 1 | SVM (RBF) | 502 | 12 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | 1.0000 |
| STAI-6 | Participant-phase majority vote | Phase 1 | SVM (RBF) | 12 | 12 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | 1.0000 |
| STAI-6 | Window-level | Phase 1 | SVM (Linear) | 502 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-6 | Participant-phase majority vote | Phase 1 | SVM (Linear) | 12 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-6 | Window-level | Phase 1 | XGBoost | 502 | 12 | 0.6275 | 0.6275 | 1.0000 | 0.6275 | 0.7711 | 0.0000 | 0.0000 | 0.0000 | 0.3856 | 0.7711 |
| STAI-6 | Participant-phase majority vote | Phase 1 | XGBoost | 12 | 12 | 0.7500 | 0.7500 | 1.0000 | 0.7500 | 0.8571 | 0.0000 | 0.0000 | 0.0000 | 0.4286 | 0.8571 |
| STAI-6 | Window-level | Phase 2 | KNN | 1614 | 12 | 0.6803 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6803 | 1.0000 | 0.8097 | 0.4049 | 0.5509 |
| STAI-6 | Participant-phase majority vote | Phase 2 | KNN | 12 | 12 | 0.6667 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6667 | 1.0000 | 0.8000 | 0.4000 | 0.5333 |
| STAI-6 | Window-level | Phase 2 | LDA | 1614 | 12 | 0.6803 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6803 | 1.0000 | 0.8097 | 0.4049 | 0.5509 |
| STAI-6 | Participant-phase majority vote | Phase 2 | LDA | 12 | 12 | 0.6667 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6667 | 1.0000 | 0.8000 | 0.4000 | 0.5333 |
| STAI-6 | Window-level | Phase 2 | Random Forest | 1614 | 12 | 0.4919 | 0.4063 | 0.1820 | 0.1686 | 0.1751 | 0.6224 | 0.6439 | 0.6329 | 0.4040 | 0.4866 |
| STAI-6 | Participant-phase majority vote | Phase 2 | Random Forest | 12 | 12 | 0.5000 | 0.3750 | 0.0000 | 0.0000 | 0.0000 | 0.6000 | 0.7500 | 0.6667 | 0.3333 | 0.4444 |
| STAI-6 | Window-level | Phase 2 | SVM (RBF) | 1614 | 12 | 0.3197 | 0.5000 | 0.3197 | 1.0000 | 0.4845 | 0.0000 | 0.0000 | 0.0000 | 0.2423 | 0.1549 |
| STAI-6 | Participant-phase majority vote | Phase 2 | SVM (RBF) | 12 | 12 | 0.3333 | 0.5000 | 0.3333 | 1.0000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.2500 | 0.1667 |
| STAI-6 | Window-level | Phase 2 | SVM (Linear) | 1614 | 12 | 0.6803 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6803 | 1.0000 | 0.8097 | 0.4049 | 0.5509 |
| STAI-6 | Participant-phase majority vote | Phase 2 | SVM (Linear) | 12 | 12 | 0.6667 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6667 | 1.0000 | 0.8000 | 0.4000 | 0.5333 |
| STAI-6 | Window-level | Phase 2 | XGBoost | 1614 | 12 | 0.3866 | 0.4233 | 0.2667 | 0.5252 | 0.3538 | 0.5903 | 0.3215 | 0.4163 | 0.3850 | 0.3963 |
| STAI-6 | Participant-phase majority vote | Phase 2 | XGBoost | 12 | 12 | 0.3333 | 0.3750 | 0.2500 | 0.5000 | 0.3333 | 0.5000 | 0.2500 | 0.3333 | 0.3333 | 0.3333 |
| STAI-6 | Window-level | Phase 3 | KNN | 230 | 12 | 0.6565 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6565 | 1.0000 | 0.7927 | 0.3963 | 0.5204 |
| STAI-6 | Participant-phase majority vote | Phase 3 | KNN | 12 | 12 | 0.6667 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6667 | 1.0000 | 0.8000 | 0.4000 | 0.5333 |
| STAI-6 | Window-level | Phase 3 | LDA | 230 | 12 | 0.6565 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6565 | 1.0000 | 0.7927 | 0.3963 | 0.5204 |
| STAI-6 | Participant-phase majority vote | Phase 3 | LDA | 12 | 12 | 0.6667 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6667 | 1.0000 | 0.8000 | 0.4000 | 0.5333 |
| STAI-6 | Window-level | Phase 3 | Random Forest | 230 | 12 | 0.4870 | 0.3739 | 0.0244 | 0.0127 | 0.0167 | 0.5873 | 0.7351 | 0.6529 | 0.3348 | 0.4344 |
| STAI-6 | Participant-phase majority vote | Phase 3 | Random Forest | 12 | 12 | 0.5000 | 0.3750 | 0.0000 | 0.0000 | 0.0000 | 0.6000 | 0.7500 | 0.6667 | 0.3333 | 0.4444 |
| STAI-6 | Window-level | Phase 3 | SVM (RBF) | 230 | 12 | 0.3435 | 0.5000 | 0.3435 | 1.0000 | 0.5113 | 0.0000 | 0.0000 | 0.0000 | 0.2557 | 0.1756 |
| STAI-6 | Participant-phase majority vote | Phase 3 | SVM (RBF) | 12 | 12 | 0.3333 | 0.5000 | 0.3333 | 1.0000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.2500 | 0.1667 |
| STAI-6 | Window-level | Phase 3 | SVM (Linear) | 230 | 12 | 0.6565 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6565 | 1.0000 | 0.7927 | 0.3963 | 0.5204 |
| STAI-6 | Participant-phase majority vote | Phase 3 | SVM (Linear) | 12 | 12 | 0.6667 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6667 | 1.0000 | 0.8000 | 0.4000 | 0.5333 |
| STAI-6 | Window-level | Phase 3 | XGBoost | 230 | 12 | 0.5130 | 0.5054 | 0.3486 | 0.4810 | 0.4043 | 0.6612 | 0.5298 | 0.5882 | 0.4962 | 0.5250 |
| STAI-6 | Participant-phase majority vote | Phase 3 | XGBoost | 12 | 12 | 0.5000 | 0.5000 | 0.3333 | 0.5000 | 0.4000 | 0.6667 | 0.5000 | 0.5714 | 0.4857 | 0.5143 |
| STAI-20 | Window-level | All phases | KNN | 2346 | 12 | 0.4710 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.4710 | 1.0000 | 0.6404 | 0.3202 | 0.3016 |
| STAI-20 | Participant-phase majority vote | All phases | KNN | 36 | 12 | 0.3889 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.3889 | 1.0000 | 0.5600 | 0.2800 | 0.2178 |
| STAI-20 | Window-level | All phases | LDA | 2346 | 12 | 0.4710 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.4710 | 1.0000 | 0.6404 | 0.3202 | 0.3016 |
| STAI-20 | Participant-phase majority vote | All phases | LDA | 36 | 12 | 0.3889 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.3889 | 1.0000 | 0.5600 | 0.2800 | 0.2178 |
| STAI-20 | Window-level | All phases | Random Forest | 2346 | 12 | 0.5149 | 0.5267 | 0.5735 | 0.3239 | 0.4140 | 0.4900 | 0.7294 | 0.5862 | 0.5001 | 0.4951 |
| STAI-20 | Participant-phase majority vote | All phases | Random Forest | 36 | 12 | 0.5000 | 0.5649 | 0.7500 | 0.2727 | 0.4000 | 0.4286 | 0.8571 | 0.5714 | 0.4857 | 0.4667 |
| STAI-20 | Window-level | All phases | SVM (RBF) | 2346 | 12 | 0.5290 | 0.5000 | 0.5290 | 1.0000 | 0.6919 | 0.0000 | 0.0000 | 0.0000 | 0.3460 | 0.3660 |
| STAI-20 | Participant-phase majority vote | All phases | SVM (RBF) | 36 | 12 | 0.6111 | 0.5000 | 0.6111 | 1.0000 | 0.7586 | 0.0000 | 0.0000 | 0.0000 | 0.3793 | 0.4636 |
| STAI-20 | Window-level | All phases | SVM (Linear) | 2346 | 12 | 0.4710 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.4710 | 1.0000 | 0.6404 | 0.3202 | 0.3016 |
| STAI-20 | Participant-phase majority vote | All phases | SVM (Linear) | 36 | 12 | 0.3889 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.3889 | 1.0000 | 0.5600 | 0.2800 | 0.2178 |
| STAI-20 | Window-level | All phases | XGBoost | 2346 | 12 | 0.5094 | 0.5028 | 0.5312 | 0.6164 | 0.5707 | 0.4746 | 0.3891 | 0.4276 | 0.4992 | 0.5033 |
| STAI-20 | Participant-phase majority vote | All phases | XGBoost | 36 | 12 | 0.5833 | 0.5552 | 0.6522 | 0.6818 | 0.6667 | 0.4615 | 0.4286 | 0.4444 | 0.5556 | 0.5802 |
| STAI-20 | Window-level | Phase 1 | KNN | 502 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-20 | Participant-phase majority vote | Phase 1 | KNN | 12 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-20 | Window-level | Phase 1 | LDA | 502 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-20 | Participant-phase majority vote | Phase 1 | LDA | 12 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-20 | Window-level | Phase 1 | Random Forest | 502 | 12 | 0.3625 | 0.3625 | 1.0000 | 0.3625 | 0.5322 | 0.0000 | 0.0000 | 0.0000 | 0.2661 | 0.5322 |
| STAI-20 | Participant-phase majority vote | Phase 1 | Random Forest | 12 | 12 | 0.3333 | 0.3333 | 1.0000 | 0.3333 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.2500 | 0.5000 |
| STAI-20 | Window-level | Phase 1 | SVM (RBF) | 502 | 12 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | 1.0000 |
| STAI-20 | Participant-phase majority vote | Phase 1 | SVM (RBF) | 12 | 12 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.5000 | 1.0000 |
| STAI-20 | Window-level | Phase 1 | SVM (Linear) | 502 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-20 | Participant-phase majority vote | Phase 1 | SVM (Linear) | 12 | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| STAI-20 | Window-level | Phase 1 | XGBoost | 502 | 12 | 0.6275 | 0.6275 | 1.0000 | 0.6275 | 0.7711 | 0.0000 | 0.0000 | 0.0000 | 0.3856 | 0.7711 |
| STAI-20 | Participant-phase majority vote | Phase 1 | XGBoost | 12 | 12 | 0.7500 | 0.7500 | 1.0000 | 0.7500 | 0.8571 | 0.0000 | 0.0000 | 0.0000 | 0.4286 | 0.8571 |
| STAI-20 | Window-level | Phase 2 | KNN | 1614 | 12 | 0.5967 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5967 | 1.0000 | 0.7474 | 0.3737 | 0.4459 |
| STAI-20 | Participant-phase majority vote | Phase 2 | KNN | 12 | 12 | 0.5833 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5833 | 1.0000 | 0.7368 | 0.3684 | 0.4298 |
| STAI-20 | Window-level | Phase 2 | LDA | 1614 | 12 | 0.5967 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5967 | 1.0000 | 0.7474 | 0.3737 | 0.4459 |
| STAI-20 | Participant-phase majority vote | Phase 2 | LDA | 12 | 12 | 0.5833 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5833 | 1.0000 | 0.7368 | 0.3684 | 0.4298 |
| STAI-20 | Window-level | Phase 2 | Random Forest | 1614 | 12 | 0.5657 | 0.5273 | 0.4477 | 0.3287 | 0.3791 | 0.6153 | 0.7259 | 0.6660 | 0.5226 | 0.5503 |
| STAI-20 | Participant-phase majority vote | Phase 2 | Random Forest | 12 | 12 | 0.5833 | 0.5286 | 0.5000 | 0.2000 | 0.2857 | 0.6000 | 0.8571 | 0.7059 | 0.4958 | 0.5308 |
| STAI-20 | Window-level | Phase 2 | SVM (RBF) | 1614 | 12 | 0.4033 | 0.5000 | 0.4033 | 1.0000 | 0.5748 | 0.0000 | 0.0000 | 0.0000 | 0.2874 | 0.2319 |
| STAI-20 | Participant-phase majority vote | Phase 2 | SVM (RBF) | 12 | 12 | 0.4167 | 0.5000 | 0.4167 | 1.0000 | 0.5882 | 0.0000 | 0.0000 | 0.0000 | 0.2941 | 0.2451 |
| STAI-20 | Window-level | Phase 2 | SVM (Linear) | 1614 | 12 | 0.5967 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5967 | 1.0000 | 0.7474 | 0.3737 | 0.4459 |
| STAI-20 | Participant-phase majority vote | Phase 2 | SVM (Linear) | 12 | 12 | 0.5833 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5833 | 1.0000 | 0.7368 | 0.3684 | 0.4298 |
| STAI-20 | Window-level | Phase 2 | XGBoost | 1614 | 12 | 0.4665 | 0.4912 | 0.3967 | 0.6190 | 0.4835 | 0.5853 | 0.3634 | 0.4484 | 0.4660 | 0.4626 |
| STAI-20 | Participant-phase majority vote | Phase 2 | XGBoost | 12 | 12 | 0.4167 | 0.4429 | 0.3750 | 0.6000 | 0.4615 | 0.5000 | 0.2857 | 0.3636 | 0.4126 | 0.4044 |
| STAI-20 | Window-level | Phase 3 | KNN | 230 | 12 | 0.6174 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6174 | 1.0000 | 0.7634 | 0.3817 | 0.4713 |
| STAI-20 | Participant-phase majority vote | Phase 3 | KNN | 12 | 12 | 0.5833 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5833 | 1.0000 | 0.7368 | 0.3684 | 0.4298 |
| STAI-20 | Window-level | Phase 3 | LDA | 230 | 12 | 0.6174 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6174 | 1.0000 | 0.7634 | 0.3817 | 0.4713 |
| STAI-20 | Participant-phase majority vote | Phase 3 | LDA | 12 | 12 | 0.5833 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5833 | 1.0000 | 0.7368 | 0.3684 | 0.4298 |
| STAI-20 | Window-level | Phase 3 | Random Forest | 230 | 12 | 0.4913 | 0.4109 | 0.1463 | 0.0682 | 0.0930 | 0.5661 | 0.7535 | 0.6465 | 0.3698 | 0.4348 |
| STAI-20 | Participant-phase majority vote | Phase 3 | Random Forest | 12 | 12 | 0.5833 | 0.5286 | 0.5000 | 0.2000 | 0.2857 | 0.6000 | 0.8571 | 0.7059 | 0.4958 | 0.5308 |
| STAI-20 | Window-level | Phase 3 | SVM (RBF) | 230 | 12 | 0.3826 | 0.5000 | 0.3826 | 1.0000 | 0.5535 | 0.0000 | 0.0000 | 0.0000 | 0.2767 | 0.2118 |
| STAI-20 | Participant-phase majority vote | Phase 3 | SVM (RBF) | 12 | 12 | 0.4167 | 0.5000 | 0.4167 | 1.0000 | 0.5882 | 0.0000 | 0.0000 | 0.0000 | 0.2941 | 0.2451 |
| STAI-20 | Window-level | Phase 3 | SVM (Linear) | 230 | 12 | 0.6174 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.6174 | 1.0000 | 0.7634 | 0.3817 | 0.4713 |
| STAI-20 | Participant-phase majority vote | Phase 3 | SVM (Linear) | 12 | 12 | 0.5833 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.5833 | 1.0000 | 0.7368 | 0.3684 | 0.4298 |
| STAI-20 | Window-level | Phase 3 | XGBoost | 230 | 12 | 0.5522 | 0.5487 | 0.4312 | 0.5341 | 0.4772 | 0.6612 | 0.5634 | 0.6084 | 0.5428 | 0.5582 |
| STAI-20 | Participant-phase majority vote | Phase 3 | XGBoost | 12 | 12 | 0.5833 | 0.5857 | 0.5000 | 0.6000 | 0.5455 | 0.6667 | 0.5714 | 0.6154 | 0.5804 | 0.5862 |


## Complete classification-report output (384 class/average rows)

| Target  | Unit                            | Phase      | Model         | Class / average     | Precision | Recall | F1     | Support |
| ------- | ------------------------------- | ---------- | ------------- | ------------------- | --------- | ------ | ------ | ------- |
| STAI-6  | Window-level                    | All phases | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 1097    |
| STAI-6  | Window-level                    | All phases | KNN           | Anxiety increased   | 0.5324    | 1.0000 | 0.6949 | 1249    |
| STAI-6  | Window-level                    | All phases | KNN           | macro avg           | 0.2662    | 0.5000 | 0.3474 | 2346    |
| STAI-6  | Window-level                    | All phases | KNN           | weighted avg        | 0.2834    | 0.5324 | 0.3699 | 2346    |
| STAI-6  | Participant-phase majority vote | All phases | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 20      |
| STAI-6  | Participant-phase majority vote | All phases | KNN           | Anxiety increased   | 0.4444    | 1.0000 | 0.6154 | 16      |
| STAI-6  | Participant-phase majority vote | All phases | KNN           | macro avg           | 0.2222    | 0.5000 | 0.3077 | 36      |
| STAI-6  | Participant-phase majority vote | All phases | KNN           | weighted avg        | 0.1975    | 0.4444 | 0.2735 | 36      |
| STAI-6  | Window-level                    | All phases | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 1097    |
| STAI-6  | Window-level                    | All phases | LDA           | Anxiety increased   | 0.5324    | 1.0000 | 0.6949 | 1249    |
| STAI-6  | Window-level                    | All phases | LDA           | macro avg           | 0.2662    | 0.5000 | 0.3474 | 2346    |
| STAI-6  | Window-level                    | All phases | LDA           | weighted avg        | 0.2834    | 0.5324 | 0.3699 | 2346    |
| STAI-6  | Participant-phase majority vote | All phases | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 20      |
| STAI-6  | Participant-phase majority vote | All phases | LDA           | Anxiety increased   | 0.4444    | 1.0000 | 0.6154 | 16      |
| STAI-6  | Participant-phase majority vote | All phases | LDA           | macro avg           | 0.2222    | 0.5000 | 0.3077 | 36      |
| STAI-6  | Participant-phase majority vote | All phases | LDA           | weighted avg        | 0.1975    | 0.4444 | 0.2735 | 36      |
| STAI-6  | Window-level                    | All phases | Random Forest | No anxiety increase | 0.3852    | 0.2461 | 0.3003 | 1097    |
| STAI-6  | Window-level                    | All phases | Random Forest | Anxiety increased   | 0.4973    | 0.6549 | 0.5653 | 1249    |
| STAI-6  | Window-level                    | All phases | Random Forest | macro avg           | 0.4412    | 0.4505 | 0.4328 | 2346    |
| STAI-6  | Window-level                    | All phases | Random Forest | weighted avg        | 0.4448    | 0.4638 | 0.4414 | 2346    |
| STAI-6  | Participant-phase majority vote | All phases | Random Forest | No anxiety increase | 0.5000    | 0.2000 | 0.2857 | 20      |
| STAI-6  | Participant-phase majority vote | All phases | Random Forest | Anxiety increased   | 0.4286    | 0.7500 | 0.5455 | 16      |
| STAI-6  | Participant-phase majority vote | All phases | Random Forest | macro avg           | 0.4643    | 0.4750 | 0.4156 | 36      |
| STAI-6  | Participant-phase majority vote | All phases | Random Forest | weighted avg        | 0.4683    | 0.4444 | 0.4012 | 36      |
| STAI-6  | Window-level                    | All phases | SVM (RBF)     | No anxiety increase | 0.4676    | 1.0000 | 0.6372 | 1097    |
| STAI-6  | Window-level                    | All phases | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 1249    |
| STAI-6  | Window-level                    | All phases | SVM (RBF)     | macro avg           | 0.2338    | 0.5000 | 0.3186 | 2346    |
| STAI-6  | Window-level                    | All phases | SVM (RBF)     | weighted avg        | 0.2187    | 0.4676 | 0.2980 | 2346    |
| STAI-6  | Participant-phase majority vote | All phases | SVM (RBF)     | No anxiety increase | 0.5556    | 1.0000 | 0.7143 | 20      |
| STAI-6  | Participant-phase majority vote | All phases | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 16      |
| STAI-6  | Participant-phase majority vote | All phases | SVM (RBF)     | macro avg           | 0.2778    | 0.5000 | 0.3571 | 36      |
| STAI-6  | Participant-phase majority vote | All phases | SVM (RBF)     | weighted avg        | 0.3086    | 0.5556 | 0.3968 | 36      |
| STAI-6  | Window-level                    | All phases | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 1097    |
| STAI-6  | Window-level                    | All phases | SVM (Linear)  | Anxiety increased   | 0.5324    | 1.0000 | 0.6949 | 1249    |
| STAI-6  | Window-level                    | All phases | SVM (Linear)  | macro avg           | 0.2662    | 0.5000 | 0.3474 | 2346    |
| STAI-6  | Window-level                    | All phases | SVM (Linear)  | weighted avg        | 0.2834    | 0.5324 | 0.3699 | 2346    |
| STAI-6  | Participant-phase majority vote | All phases | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 20      |
| STAI-6  | Participant-phase majority vote | All phases | SVM (Linear)  | Anxiety increased   | 0.4444    | 1.0000 | 0.6154 | 16      |
| STAI-6  | Participant-phase majority vote | All phases | SVM (Linear)  | macro avg           | 0.2222    | 0.5000 | 0.3077 | 36      |
| STAI-6  | Participant-phase majority vote | All phases | SVM (Linear)  | weighted avg        | 0.1975    | 0.4444 | 0.2735 | 36      |
| STAI-6  | Window-level                    | All phases | XGBoost       | No anxiety increase | 0.4333    | 0.5688 | 0.4919 | 1097    |
| STAI-6  | Window-level                    | All phases | XGBoost       | Anxiety increased   | 0.4779    | 0.3467 | 0.4019 | 1249    |
| STAI-6  | Window-level                    | All phases | XGBoost       | macro avg           | 0.4556    | 0.4578 | 0.4469 | 2346    |
| STAI-6  | Window-level                    | All phases | XGBoost       | weighted avg        | 0.4571    | 0.4506 | 0.4440 | 2346    |
| STAI-6  | Participant-phase majority vote | All phases | XGBoost       | No anxiety increase | 0.5652    | 0.6500 | 0.6047 | 20      |
| STAI-6  | Participant-phase majority vote | All phases | XGBoost       | Anxiety increased   | 0.4615    | 0.3750 | 0.4138 | 16      |
| STAI-6  | Participant-phase majority vote | All phases | XGBoost       | macro avg           | 0.5134    | 0.5125 | 0.5092 | 36      |
| STAI-6  | Participant-phase majority vote | All phases | XGBoost       | weighted avg        | 0.5191    | 0.5278 | 0.5198 | 36      |
| STAI-6  | Window-level                    | Phase 1    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | KNN           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Window-level                    | Phase 1    | KNN           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | KNN           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Participant-phase majority vote | Phase 1    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | KNN           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Participant-phase majority vote | Phase 1    | KNN           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | KNN           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Window-level                    | Phase 1    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | LDA           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Window-level                    | Phase 1    | LDA           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | LDA           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Participant-phase majority vote | Phase 1    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | LDA           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Participant-phase majority vote | Phase 1    | LDA           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | LDA           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Window-level                    | Phase 1    | Random Forest | No anxiety increase | 1.0000    | 0.3625 | 0.5322 | 502     |
| STAI-6  | Window-level                    | Phase 1    | Random Forest | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Window-level                    | Phase 1    | Random Forest | macro avg           | 0.5000    | 0.1813 | 0.2661 | 502     |
| STAI-6  | Window-level                    | Phase 1    | Random Forest | weighted avg        | 1.0000    | 0.3625 | 0.5322 | 502     |
| STAI-6  | Participant-phase majority vote | Phase 1    | Random Forest | No anxiety increase | 1.0000    | 0.3333 | 0.5000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | Random Forest | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Participant-phase majority vote | Phase 1    | Random Forest | macro avg           | 0.5000    | 0.1667 | 0.2500 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | Random Forest | weighted avg        | 1.0000    | 0.3333 | 0.5000 | 12      |
| STAI-6  | Window-level                    | Phase 1    | SVM (RBF)     | No anxiety increase | 1.0000    | 1.0000 | 1.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Window-level                    | Phase 1    | SVM (RBF)     | macro avg           | 0.5000    | 0.5000 | 0.5000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | SVM (RBF)     | weighted avg        | 1.0000    | 1.0000 | 1.0000 | 502     |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (RBF)     | No anxiety increase | 1.0000    | 1.0000 | 1.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (RBF)     | macro avg           | 0.5000    | 0.5000 | 0.5000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (RBF)     | weighted avg        | 1.0000    | 1.0000 | 1.0000 | 12      |
| STAI-6  | Window-level                    | Phase 1    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | SVM (Linear)  | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Window-level                    | Phase 1    | SVM (Linear)  | macro avg           | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Window-level                    | Phase 1    | SVM (Linear)  | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (Linear)  | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (Linear)  | macro avg           | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | SVM (Linear)  | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-6  | Window-level                    | Phase 1    | XGBoost       | No anxiety increase | 1.0000    | 0.6275 | 0.7711 | 502     |
| STAI-6  | Window-level                    | Phase 1    | XGBoost       | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Window-level                    | Phase 1    | XGBoost       | macro avg           | 0.5000    | 0.3137 | 0.3856 | 502     |
| STAI-6  | Window-level                    | Phase 1    | XGBoost       | weighted avg        | 1.0000    | 0.6275 | 0.7711 | 502     |
| STAI-6  | Participant-phase majority vote | Phase 1    | XGBoost       | No anxiety increase | 1.0000    | 0.7500 | 0.8571 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | XGBoost       | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-6  | Participant-phase majority vote | Phase 1    | XGBoost       | macro avg           | 0.5000    | 0.3750 | 0.4286 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 1    | XGBoost       | weighted avg        | 1.0000    | 0.7500 | 0.8571 | 12      |
| STAI-6  | Window-level                    | Phase 2    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 516     |
| STAI-6  | Window-level                    | Phase 2    | KNN           | Anxiety increased   | 0.6803    | 1.0000 | 0.8097 | 1098    |
| STAI-6  | Window-level                    | Phase 2    | KNN           | macro avg           | 0.3401    | 0.5000 | 0.4049 | 1614    |
| STAI-6  | Window-level                    | Phase 2    | KNN           | weighted avg        | 0.4628    | 0.6803 | 0.5509 | 1614    |
| STAI-6  | Participant-phase majority vote | Phase 2    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 2    | KNN           | Anxiety increased   | 0.6667    | 1.0000 | 0.8000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 2    | KNN           | macro avg           | 0.3333    | 0.5000 | 0.4000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 2    | KNN           | weighted avg        | 0.4444    | 0.6667 | 0.5333 | 12      |
| STAI-6  | Window-level                    | Phase 2    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 516     |
| STAI-6  | Window-level                    | Phase 2    | LDA           | Anxiety increased   | 0.6803    | 1.0000 | 0.8097 | 1098    |
| STAI-6  | Window-level                    | Phase 2    | LDA           | macro avg           | 0.3401    | 0.5000 | 0.4049 | 1614    |
| STAI-6  | Window-level                    | Phase 2    | LDA           | weighted avg        | 0.4628    | 0.6803 | 0.5509 | 1614    |
| STAI-6  | Participant-phase majority vote | Phase 2    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 2    | LDA           | Anxiety increased   | 0.6667    | 1.0000 | 0.8000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 2    | LDA           | macro avg           | 0.3333    | 0.5000 | 0.4000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 2    | LDA           | weighted avg        | 0.4444    | 0.6667 | 0.5333 | 12      |
| STAI-6  | Window-level                    | Phase 2    | Random Forest | No anxiety increase | 0.1820    | 0.1686 | 0.1751 | 516     |
| STAI-6  | Window-level                    | Phase 2    | Random Forest | Anxiety increased   | 0.6224    | 0.6439 | 0.6329 | 1098    |
| STAI-6  | Window-level                    | Phase 2    | Random Forest | macro avg           | 0.4022    | 0.4063 | 0.4040 | 1614    |
| STAI-6  | Window-level                    | Phase 2    | Random Forest | weighted avg        | 0.4816    | 0.4919 | 0.4866 | 1614    |
| STAI-6  | Participant-phase majority vote | Phase 2    | Random Forest | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 2    | Random Forest | Anxiety increased   | 0.6000    | 0.7500 | 0.6667 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 2    | Random Forest | macro avg           | 0.3000    | 0.3750 | 0.3333 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 2    | Random Forest | weighted avg        | 0.4000    | 0.5000 | 0.4444 | 12      |
| STAI-6  | Window-level                    | Phase 2    | SVM (RBF)     | No anxiety increase | 0.3197    | 1.0000 | 0.4845 | 516     |
| STAI-6  | Window-level                    | Phase 2    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 1098    |
| STAI-6  | Window-level                    | Phase 2    | SVM (RBF)     | macro avg           | 0.1599    | 0.5000 | 0.2423 | 1614    |
| STAI-6  | Window-level                    | Phase 2    | SVM (RBF)     | weighted avg        | 0.1022    | 0.3197 | 0.1549 | 1614    |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (RBF)     | No anxiety increase | 0.3333    | 1.0000 | 0.5000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (RBF)     | macro avg           | 0.1667    | 0.5000 | 0.2500 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (RBF)     | weighted avg        | 0.1111    | 0.3333 | 0.1667 | 12      |
| STAI-6  | Window-level                    | Phase 2    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 516     |
| STAI-6  | Window-level                    | Phase 2    | SVM (Linear)  | Anxiety increased   | 0.6803    | 1.0000 | 0.8097 | 1098    |
| STAI-6  | Window-level                    | Phase 2    | SVM (Linear)  | macro avg           | 0.3401    | 0.5000 | 0.4049 | 1614    |
| STAI-6  | Window-level                    | Phase 2    | SVM (Linear)  | weighted avg        | 0.4628    | 0.6803 | 0.5509 | 1614    |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (Linear)  | Anxiety increased   | 0.6667    | 1.0000 | 0.8000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (Linear)  | macro avg           | 0.3333    | 0.5000 | 0.4000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 2    | SVM (Linear)  | weighted avg        | 0.4444    | 0.6667 | 0.5333 | 12      |
| STAI-6  | Window-level                    | Phase 2    | XGBoost       | No anxiety increase | 0.2667    | 0.5252 | 0.3538 | 516     |
| STAI-6  | Window-level                    | Phase 2    | XGBoost       | Anxiety increased   | 0.5903    | 0.3215 | 0.4163 | 1098    |
| STAI-6  | Window-level                    | Phase 2    | XGBoost       | macro avg           | 0.4285    | 0.4233 | 0.3850 | 1614    |
| STAI-6  | Window-level                    | Phase 2    | XGBoost       | weighted avg        | 0.4869    | 0.3866 | 0.3963 | 1614    |
| STAI-6  | Participant-phase majority vote | Phase 2    | XGBoost       | No anxiety increase | 0.2500    | 0.5000 | 0.3333 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 2    | XGBoost       | Anxiety increased   | 0.5000    | 0.2500 | 0.3333 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 2    | XGBoost       | macro avg           | 0.3750    | 0.3750 | 0.3333 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 2    | XGBoost       | weighted avg        | 0.4167    | 0.3333 | 0.3333 | 12      |
| STAI-6  | Window-level                    | Phase 3    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 79      |
| STAI-6  | Window-level                    | Phase 3    | KNN           | Anxiety increased   | 0.6565    | 1.0000 | 0.7927 | 151     |
| STAI-6  | Window-level                    | Phase 3    | KNN           | macro avg           | 0.3283    | 0.5000 | 0.3963 | 230     |
| STAI-6  | Window-level                    | Phase 3    | KNN           | weighted avg        | 0.4310    | 0.6565 | 0.5204 | 230     |
| STAI-6  | Participant-phase majority vote | Phase 3    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 3    | KNN           | Anxiety increased   | 0.6667    | 1.0000 | 0.8000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 3    | KNN           | macro avg           | 0.3333    | 0.5000 | 0.4000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 3    | KNN           | weighted avg        | 0.4444    | 0.6667 | 0.5333 | 12      |
| STAI-6  | Window-level                    | Phase 3    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 79      |
| STAI-6  | Window-level                    | Phase 3    | LDA           | Anxiety increased   | 0.6565    | 1.0000 | 0.7927 | 151     |
| STAI-6  | Window-level                    | Phase 3    | LDA           | macro avg           | 0.3283    | 0.5000 | 0.3963 | 230     |
| STAI-6  | Window-level                    | Phase 3    | LDA           | weighted avg        | 0.4310    | 0.6565 | 0.5204 | 230     |
| STAI-6  | Participant-phase majority vote | Phase 3    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 3    | LDA           | Anxiety increased   | 0.6667    | 1.0000 | 0.8000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 3    | LDA           | macro avg           | 0.3333    | 0.5000 | 0.4000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 3    | LDA           | weighted avg        | 0.4444    | 0.6667 | 0.5333 | 12      |
| STAI-6  | Window-level                    | Phase 3    | Random Forest | No anxiety increase | 0.0244    | 0.0127 | 0.0167 | 79      |
| STAI-6  | Window-level                    | Phase 3    | Random Forest | Anxiety increased   | 0.5873    | 0.7351 | 0.6529 | 151     |
| STAI-6  | Window-level                    | Phase 3    | Random Forest | macro avg           | 0.3058    | 0.3739 | 0.3348 | 230     |
| STAI-6  | Window-level                    | Phase 3    | Random Forest | weighted avg        | 0.3940    | 0.4870 | 0.4344 | 230     |
| STAI-6  | Participant-phase majority vote | Phase 3    | Random Forest | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 3    | Random Forest | Anxiety increased   | 0.6000    | 0.7500 | 0.6667 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 3    | Random Forest | macro avg           | 0.3000    | 0.3750 | 0.3333 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 3    | Random Forest | weighted avg        | 0.4000    | 0.5000 | 0.4444 | 12      |
| STAI-6  | Window-level                    | Phase 3    | SVM (RBF)     | No anxiety increase | 0.3435    | 1.0000 | 0.5113 | 79      |
| STAI-6  | Window-level                    | Phase 3    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 151     |
| STAI-6  | Window-level                    | Phase 3    | SVM (RBF)     | macro avg           | 0.1717    | 0.5000 | 0.2557 | 230     |
| STAI-6  | Window-level                    | Phase 3    | SVM (RBF)     | weighted avg        | 0.1180    | 0.3435 | 0.1756 | 230     |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (RBF)     | No anxiety increase | 0.3333    | 1.0000 | 0.5000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (RBF)     | macro avg           | 0.1667    | 0.5000 | 0.2500 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (RBF)     | weighted avg        | 0.1111    | 0.3333 | 0.1667 | 12      |
| STAI-6  | Window-level                    | Phase 3    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 79      |
| STAI-6  | Window-level                    | Phase 3    | SVM (Linear)  | Anxiety increased   | 0.6565    | 1.0000 | 0.7927 | 151     |
| STAI-6  | Window-level                    | Phase 3    | SVM (Linear)  | macro avg           | 0.3283    | 0.5000 | 0.3963 | 230     |
| STAI-6  | Window-level                    | Phase 3    | SVM (Linear)  | weighted avg        | 0.4310    | 0.6565 | 0.5204 | 230     |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (Linear)  | Anxiety increased   | 0.6667    | 1.0000 | 0.8000 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (Linear)  | macro avg           | 0.3333    | 0.5000 | 0.4000 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 3    | SVM (Linear)  | weighted avg        | 0.4444    | 0.6667 | 0.5333 | 12      |
| STAI-6  | Window-level                    | Phase 3    | XGBoost       | No anxiety increase | 0.3486    | 0.4810 | 0.4043 | 79      |
| STAI-6  | Window-level                    | Phase 3    | XGBoost       | Anxiety increased   | 0.6612    | 0.5298 | 0.5882 | 151     |
| STAI-6  | Window-level                    | Phase 3    | XGBoost       | macro avg           | 0.5049    | 0.5054 | 0.4962 | 230     |
| STAI-6  | Window-level                    | Phase 3    | XGBoost       | weighted avg        | 0.5538    | 0.5130 | 0.5250 | 230     |
| STAI-6  | Participant-phase majority vote | Phase 3    | XGBoost       | No anxiety increase | 0.3333    | 0.5000 | 0.4000 | 4       |
| STAI-6  | Participant-phase majority vote | Phase 3    | XGBoost       | Anxiety increased   | 0.6667    | 0.5000 | 0.5714 | 8       |
| STAI-6  | Participant-phase majority vote | Phase 3    | XGBoost       | macro avg           | 0.5000    | 0.5000 | 0.4857 | 12      |
| STAI-6  | Participant-phase majority vote | Phase 3    | XGBoost       | weighted avg        | 0.5556    | 0.5000 | 0.5143 | 12      |
| STAI-20 | Window-level                    | All phases | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 1241    |
| STAI-20 | Window-level                    | All phases | KNN           | Anxiety increased   | 0.4710    | 1.0000 | 0.6404 | 1105    |
| STAI-20 | Window-level                    | All phases | KNN           | macro avg           | 0.2355    | 0.5000 | 0.3202 | 2346    |
| STAI-20 | Window-level                    | All phases | KNN           | weighted avg        | 0.2219    | 0.4710 | 0.3016 | 2346    |
| STAI-20 | Participant-phase majority vote | All phases | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 22      |
| STAI-20 | Participant-phase majority vote | All phases | KNN           | Anxiety increased   | 0.3889    | 1.0000 | 0.5600 | 14      |
| STAI-20 | Participant-phase majority vote | All phases | KNN           | macro avg           | 0.1944    | 0.5000 | 0.2800 | 36      |
| STAI-20 | Participant-phase majority vote | All phases | KNN           | weighted avg        | 0.1512    | 0.3889 | 0.2178 | 36      |
| STAI-20 | Window-level                    | All phases | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 1241    |
| STAI-20 | Window-level                    | All phases | LDA           | Anxiety increased   | 0.4710    | 1.0000 | 0.6404 | 1105    |
| STAI-20 | Window-level                    | All phases | LDA           | macro avg           | 0.2355    | 0.5000 | 0.3202 | 2346    |
| STAI-20 | Window-level                    | All phases | LDA           | weighted avg        | 0.2219    | 0.4710 | 0.3016 | 2346    |
| STAI-20 | Participant-phase majority vote | All phases | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 22      |
| STAI-20 | Participant-phase majority vote | All phases | LDA           | Anxiety increased   | 0.3889    | 1.0000 | 0.5600 | 14      |
| STAI-20 | Participant-phase majority vote | All phases | LDA           | macro avg           | 0.1944    | 0.5000 | 0.2800 | 36      |
| STAI-20 | Participant-phase majority vote | All phases | LDA           | weighted avg        | 0.1512    | 0.3889 | 0.2178 | 36      |
| STAI-20 | Window-level                    | All phases | Random Forest | No anxiety increase | 0.5735    | 0.3239 | 0.4140 | 1241    |
| STAI-20 | Window-level                    | All phases | Random Forest | Anxiety increased   | 0.4900    | 0.7294 | 0.5862 | 1105    |
| STAI-20 | Window-level                    | All phases | Random Forest | macro avg           | 0.5317    | 0.5267 | 0.5001 | 2346    |
| STAI-20 | Window-level                    | All phases | Random Forest | weighted avg        | 0.5341    | 0.5149 | 0.4951 | 2346    |
| STAI-20 | Participant-phase majority vote | All phases | Random Forest | No anxiety increase | 0.7500    | 0.2727 | 0.4000 | 22      |
| STAI-20 | Participant-phase majority vote | All phases | Random Forest | Anxiety increased   | 0.4286    | 0.8571 | 0.5714 | 14      |
| STAI-20 | Participant-phase majority vote | All phases | Random Forest | macro avg           | 0.5893    | 0.5649 | 0.4857 | 36      |
| STAI-20 | Participant-phase majority vote | All phases | Random Forest | weighted avg        | 0.6250    | 0.5000 | 0.4667 | 36      |
| STAI-20 | Window-level                    | All phases | SVM (RBF)     | No anxiety increase | 0.5290    | 1.0000 | 0.6919 | 1241    |
| STAI-20 | Window-level                    | All phases | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 1105    |
| STAI-20 | Window-level                    | All phases | SVM (RBF)     | macro avg           | 0.2645    | 0.5000 | 0.3460 | 2346    |
| STAI-20 | Window-level                    | All phases | SVM (RBF)     | weighted avg        | 0.2798    | 0.5290 | 0.3660 | 2346    |
| STAI-20 | Participant-phase majority vote | All phases | SVM (RBF)     | No anxiety increase | 0.6111    | 1.0000 | 0.7586 | 22      |
| STAI-20 | Participant-phase majority vote | All phases | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 14      |
| STAI-20 | Participant-phase majority vote | All phases | SVM (RBF)     | macro avg           | 0.3056    | 0.5000 | 0.3793 | 36      |
| STAI-20 | Participant-phase majority vote | All phases | SVM (RBF)     | weighted avg        | 0.3735    | 0.6111 | 0.4636 | 36      |
| STAI-20 | Window-level                    | All phases | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 1241    |
| STAI-20 | Window-level                    | All phases | SVM (Linear)  | Anxiety increased   | 0.4710    | 1.0000 | 0.6404 | 1105    |
| STAI-20 | Window-level                    | All phases | SVM (Linear)  | macro avg           | 0.2355    | 0.5000 | 0.3202 | 2346    |
| STAI-20 | Window-level                    | All phases | SVM (Linear)  | weighted avg        | 0.2219    | 0.4710 | 0.3016 | 2346    |
| STAI-20 | Participant-phase majority vote | All phases | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 22      |
| STAI-20 | Participant-phase majority vote | All phases | SVM (Linear)  | Anxiety increased   | 0.3889    | 1.0000 | 0.5600 | 14      |
| STAI-20 | Participant-phase majority vote | All phases | SVM (Linear)  | macro avg           | 0.1944    | 0.5000 | 0.2800 | 36      |
| STAI-20 | Participant-phase majority vote | All phases | SVM (Linear)  | weighted avg        | 0.1512    | 0.3889 | 0.2178 | 36      |
| STAI-20 | Window-level                    | All phases | XGBoost       | No anxiety increase | 0.5312    | 0.6164 | 0.5707 | 1241    |
| STAI-20 | Window-level                    | All phases | XGBoost       | Anxiety increased   | 0.4746    | 0.3891 | 0.4276 | 1105    |
| STAI-20 | Window-level                    | All phases | XGBoost       | macro avg           | 0.5029    | 0.5028 | 0.4992 | 2346    |
| STAI-20 | Window-level                    | All phases | XGBoost       | weighted avg        | 0.5046    | 0.5094 | 0.5033 | 2346    |
| STAI-20 | Participant-phase majority vote | All phases | XGBoost       | No anxiety increase | 0.6522    | 0.6818 | 0.6667 | 22      |
| STAI-20 | Participant-phase majority vote | All phases | XGBoost       | Anxiety increased   | 0.4615    | 0.4286 | 0.4444 | 14      |
| STAI-20 | Participant-phase majority vote | All phases | XGBoost       | macro avg           | 0.5569    | 0.5552 | 0.5556 | 36      |
| STAI-20 | Participant-phase majority vote | All phases | XGBoost       | weighted avg        | 0.5780    | 0.5833 | 0.5802 | 36      |
| STAI-20 | Window-level                    | Phase 1    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | KNN           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Window-level                    | Phase 1    | KNN           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | KNN           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Participant-phase majority vote | Phase 1    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | KNN           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Participant-phase majority vote | Phase 1    | KNN           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | KNN           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Window-level                    | Phase 1    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | LDA           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Window-level                    | Phase 1    | LDA           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | LDA           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Participant-phase majority vote | Phase 1    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | LDA           | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Participant-phase majority vote | Phase 1    | LDA           | macro avg           | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | LDA           | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Window-level                    | Phase 1    | Random Forest | No anxiety increase | 1.0000    | 0.3625 | 0.5322 | 502     |
| STAI-20 | Window-level                    | Phase 1    | Random Forest | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Window-level                    | Phase 1    | Random Forest | macro avg           | 0.5000    | 0.1813 | 0.2661 | 502     |
| STAI-20 | Window-level                    | Phase 1    | Random Forest | weighted avg        | 1.0000    | 0.3625 | 0.5322 | 502     |
| STAI-20 | Participant-phase majority vote | Phase 1    | Random Forest | No anxiety increase | 1.0000    | 0.3333 | 0.5000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | Random Forest | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Participant-phase majority vote | Phase 1    | Random Forest | macro avg           | 0.5000    | 0.1667 | 0.2500 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | Random Forest | weighted avg        | 1.0000    | 0.3333 | 0.5000 | 12      |
| STAI-20 | Window-level                    | Phase 1    | SVM (RBF)     | No anxiety increase | 1.0000    | 1.0000 | 1.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Window-level                    | Phase 1    | SVM (RBF)     | macro avg           | 0.5000    | 0.5000 | 0.5000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | SVM (RBF)     | weighted avg        | 1.0000    | 1.0000 | 1.0000 | 502     |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (RBF)     | No anxiety increase | 1.0000    | 1.0000 | 1.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (RBF)     | macro avg           | 0.5000    | 0.5000 | 0.5000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (RBF)     | weighted avg        | 1.0000    | 1.0000 | 1.0000 | 12      |
| STAI-20 | Window-level                    | Phase 1    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | SVM (Linear)  | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Window-level                    | Phase 1    | SVM (Linear)  | macro avg           | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Window-level                    | Phase 1    | SVM (Linear)  | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 502     |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (Linear)  | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (Linear)  | macro avg           | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | SVM (Linear)  | weighted avg        | 0.0000    | 0.0000 | 0.0000 | 12      |
| STAI-20 | Window-level                    | Phase 1    | XGBoost       | No anxiety increase | 1.0000    | 0.6275 | 0.7711 | 502     |
| STAI-20 | Window-level                    | Phase 1    | XGBoost       | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Window-level                    | Phase 1    | XGBoost       | macro avg           | 0.5000    | 0.3137 | 0.3856 | 502     |
| STAI-20 | Window-level                    | Phase 1    | XGBoost       | weighted avg        | 1.0000    | 0.6275 | 0.7711 | 502     |
| STAI-20 | Participant-phase majority vote | Phase 1    | XGBoost       | No anxiety increase | 1.0000    | 0.7500 | 0.8571 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | XGBoost       | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 0       |
| STAI-20 | Participant-phase majority vote | Phase 1    | XGBoost       | macro avg           | 0.5000    | 0.3750 | 0.4286 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 1    | XGBoost       | weighted avg        | 1.0000    | 0.7500 | 0.8571 | 12      |
| STAI-20 | Window-level                    | Phase 2    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 651     |
| STAI-20 | Window-level                    | Phase 2    | KNN           | Anxiety increased   | 0.5967    | 1.0000 | 0.7474 | 963     |
| STAI-20 | Window-level                    | Phase 2    | KNN           | macro avg           | 0.2983    | 0.5000 | 0.3737 | 1614    |
| STAI-20 | Window-level                    | Phase 2    | KNN           | weighted avg        | 0.3560    | 0.5967 | 0.4459 | 1614    |
| STAI-20 | Participant-phase majority vote | Phase 2    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 2    | KNN           | Anxiety increased   | 0.5833    | 1.0000 | 0.7368 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 2    | KNN           | macro avg           | 0.2917    | 0.5000 | 0.3684 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 2    | KNN           | weighted avg        | 0.3403    | 0.5833 | 0.4298 | 12      |
| STAI-20 | Window-level                    | Phase 2    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 651     |
| STAI-20 | Window-level                    | Phase 2    | LDA           | Anxiety increased   | 0.5967    | 1.0000 | 0.7474 | 963     |
| STAI-20 | Window-level                    | Phase 2    | LDA           | macro avg           | 0.2983    | 0.5000 | 0.3737 | 1614    |
| STAI-20 | Window-level                    | Phase 2    | LDA           | weighted avg        | 0.3560    | 0.5967 | 0.4459 | 1614    |
| STAI-20 | Participant-phase majority vote | Phase 2    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 2    | LDA           | Anxiety increased   | 0.5833    | 1.0000 | 0.7368 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 2    | LDA           | macro avg           | 0.2917    | 0.5000 | 0.3684 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 2    | LDA           | weighted avg        | 0.3403    | 0.5833 | 0.4298 | 12      |
| STAI-20 | Window-level                    | Phase 2    | Random Forest | No anxiety increase | 0.4477    | 0.3287 | 0.3791 | 651     |
| STAI-20 | Window-level                    | Phase 2    | Random Forest | Anxiety increased   | 0.6153    | 0.7259 | 0.6660 | 963     |
| STAI-20 | Window-level                    | Phase 2    | Random Forest | macro avg           | 0.5315    | 0.5273 | 0.5226 | 1614    |
| STAI-20 | Window-level                    | Phase 2    | Random Forest | weighted avg        | 0.5477    | 0.5657 | 0.5503 | 1614    |
| STAI-20 | Participant-phase majority vote | Phase 2    | Random Forest | No anxiety increase | 0.5000    | 0.2000 | 0.2857 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 2    | Random Forest | Anxiety increased   | 0.6000    | 0.8571 | 0.7059 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 2    | Random Forest | macro avg           | 0.5500    | 0.5286 | 0.4958 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 2    | Random Forest | weighted avg        | 0.5583    | 0.5833 | 0.5308 | 12      |
| STAI-20 | Window-level                    | Phase 2    | SVM (RBF)     | No anxiety increase | 0.4033    | 1.0000 | 0.5748 | 651     |
| STAI-20 | Window-level                    | Phase 2    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 963     |
| STAI-20 | Window-level                    | Phase 2    | SVM (RBF)     | macro avg           | 0.2017    | 0.5000 | 0.2874 | 1614    |
| STAI-20 | Window-level                    | Phase 2    | SVM (RBF)     | weighted avg        | 0.1627    | 0.4033 | 0.2319 | 1614    |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (RBF)     | No anxiety increase | 0.4167    | 1.0000 | 0.5882 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (RBF)     | macro avg           | 0.2083    | 0.5000 | 0.2941 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (RBF)     | weighted avg        | 0.1736    | 0.4167 | 0.2451 | 12      |
| STAI-20 | Window-level                    | Phase 2    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 651     |
| STAI-20 | Window-level                    | Phase 2    | SVM (Linear)  | Anxiety increased   | 0.5967    | 1.0000 | 0.7474 | 963     |
| STAI-20 | Window-level                    | Phase 2    | SVM (Linear)  | macro avg           | 0.2983    | 0.5000 | 0.3737 | 1614    |
| STAI-20 | Window-level                    | Phase 2    | SVM (Linear)  | weighted avg        | 0.3560    | 0.5967 | 0.4459 | 1614    |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (Linear)  | Anxiety increased   | 0.5833    | 1.0000 | 0.7368 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (Linear)  | macro avg           | 0.2917    | 0.5000 | 0.3684 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 2    | SVM (Linear)  | weighted avg        | 0.3403    | 0.5833 | 0.4298 | 12      |
| STAI-20 | Window-level                    | Phase 2    | XGBoost       | No anxiety increase | 0.3967    | 0.6190 | 0.4835 | 651     |
| STAI-20 | Window-level                    | Phase 2    | XGBoost       | Anxiety increased   | 0.5853    | 0.3634 | 0.4484 | 963     |
| STAI-20 | Window-level                    | Phase 2    | XGBoost       | macro avg           | 0.4910    | 0.4912 | 0.4660 | 1614    |
| STAI-20 | Window-level                    | Phase 2    | XGBoost       | weighted avg        | 0.5092    | 0.4665 | 0.4626 | 1614    |
| STAI-20 | Participant-phase majority vote | Phase 2    | XGBoost       | No anxiety increase | 0.3750    | 0.6000 | 0.4615 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 2    | XGBoost       | Anxiety increased   | 0.5000    | 0.2857 | 0.3636 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 2    | XGBoost       | macro avg           | 0.4375    | 0.4429 | 0.4126 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 2    | XGBoost       | weighted avg        | 0.4479    | 0.4167 | 0.4044 | 12      |
| STAI-20 | Window-level                    | Phase 3    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 88      |
| STAI-20 | Window-level                    | Phase 3    | KNN           | Anxiety increased   | 0.6174    | 1.0000 | 0.7634 | 142     |
| STAI-20 | Window-level                    | Phase 3    | KNN           | macro avg           | 0.3087    | 0.5000 | 0.3817 | 230     |
| STAI-20 | Window-level                    | Phase 3    | KNN           | weighted avg        | 0.3812    | 0.6174 | 0.4713 | 230     |
| STAI-20 | Participant-phase majority vote | Phase 3    | KNN           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 3    | KNN           | Anxiety increased   | 0.5833    | 1.0000 | 0.7368 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 3    | KNN           | macro avg           | 0.2917    | 0.5000 | 0.3684 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 3    | KNN           | weighted avg        | 0.3403    | 0.5833 | 0.4298 | 12      |
| STAI-20 | Window-level                    | Phase 3    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 88      |
| STAI-20 | Window-level                    | Phase 3    | LDA           | Anxiety increased   | 0.6174    | 1.0000 | 0.7634 | 142     |
| STAI-20 | Window-level                    | Phase 3    | LDA           | macro avg           | 0.3087    | 0.5000 | 0.3817 | 230     |
| STAI-20 | Window-level                    | Phase 3    | LDA           | weighted avg        | 0.3812    | 0.6174 | 0.4713 | 230     |
| STAI-20 | Participant-phase majority vote | Phase 3    | LDA           | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 3    | LDA           | Anxiety increased   | 0.5833    | 1.0000 | 0.7368 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 3    | LDA           | macro avg           | 0.2917    | 0.5000 | 0.3684 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 3    | LDA           | weighted avg        | 0.3403    | 0.5833 | 0.4298 | 12      |
| STAI-20 | Window-level                    | Phase 3    | Random Forest | No anxiety increase | 0.1463    | 0.0682 | 0.0930 | 88      |
| STAI-20 | Window-level                    | Phase 3    | Random Forest | Anxiety increased   | 0.5661    | 0.7535 | 0.6465 | 142     |
| STAI-20 | Window-level                    | Phase 3    | Random Forest | macro avg           | 0.3562    | 0.4109 | 0.3698 | 230     |
| STAI-20 | Window-level                    | Phase 3    | Random Forest | weighted avg        | 0.4055    | 0.4913 | 0.4348 | 230     |
| STAI-20 | Participant-phase majority vote | Phase 3    | Random Forest | No anxiety increase | 0.5000    | 0.2000 | 0.2857 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 3    | Random Forest | Anxiety increased   | 0.6000    | 0.8571 | 0.7059 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 3    | Random Forest | macro avg           | 0.5500    | 0.5286 | 0.4958 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 3    | Random Forest | weighted avg        | 0.5583    | 0.5833 | 0.5308 | 12      |
| STAI-20 | Window-level                    | Phase 3    | SVM (RBF)     | No anxiety increase | 0.3826    | 1.0000 | 0.5535 | 88      |
| STAI-20 | Window-level                    | Phase 3    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 142     |
| STAI-20 | Window-level                    | Phase 3    | SVM (RBF)     | macro avg           | 0.1913    | 0.5000 | 0.2767 | 230     |
| STAI-20 | Window-level                    | Phase 3    | SVM (RBF)     | weighted avg        | 0.1464    | 0.3826 | 0.2118 | 230     |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (RBF)     | No anxiety increase | 0.4167    | 1.0000 | 0.5882 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (RBF)     | Anxiety increased   | 0.0000    | 0.0000 | 0.0000 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (RBF)     | macro avg           | 0.2083    | 0.5000 | 0.2941 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (RBF)     | weighted avg        | 0.1736    | 0.4167 | 0.2451 | 12      |
| STAI-20 | Window-level                    | Phase 3    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 88      |
| STAI-20 | Window-level                    | Phase 3    | SVM (Linear)  | Anxiety increased   | 0.6174    | 1.0000 | 0.7634 | 142     |
| STAI-20 | Window-level                    | Phase 3    | SVM (Linear)  | macro avg           | 0.3087    | 0.5000 | 0.3817 | 230     |
| STAI-20 | Window-level                    | Phase 3    | SVM (Linear)  | weighted avg        | 0.3812    | 0.6174 | 0.4713 | 230     |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (Linear)  | No anxiety increase | 0.0000    | 0.0000 | 0.0000 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (Linear)  | Anxiety increased   | 0.5833    | 1.0000 | 0.7368 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (Linear)  | macro avg           | 0.2917    | 0.5000 | 0.3684 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 3    | SVM (Linear)  | weighted avg        | 0.3403    | 0.5833 | 0.4298 | 12      |
| STAI-20 | Window-level                    | Phase 3    | XGBoost       | No anxiety increase | 0.4312    | 0.5341 | 0.4772 | 88      |
| STAI-20 | Window-level                    | Phase 3    | XGBoost       | Anxiety increased   | 0.6612    | 0.5634 | 0.6084 | 142     |
| STAI-20 | Window-level                    | Phase 3    | XGBoost       | macro avg           | 0.5462    | 0.5487 | 0.5428 | 230     |
| STAI-20 | Window-level                    | Phase 3    | XGBoost       | weighted avg        | 0.5732    | 0.5522 | 0.5582 | 230     |
| STAI-20 | Participant-phase majority vote | Phase 3    | XGBoost       | No anxiety increase | 0.5000    | 0.6000 | 0.5455 | 5       |
| STAI-20 | Participant-phase majority vote | Phase 3    | XGBoost       | Anxiety increased   | 0.6667    | 0.5714 | 0.6154 | 7       |
| STAI-20 | Participant-phase majority vote | Phase 3    | XGBoost       | macro avg           | 0.5833    | 0.5857 | 0.5804 | 12      |
| STAI-20 | Participant-phase majority vote | Phase 3    | XGBoost       | weighted avg        | 0.5972    | 0.5833 | 0.5862 | 12      |


## Complete confusion-matrix counts (rows=true, columns=predicted)

| Target | Unit | Phase | Model | TN | FP | FN | TP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STAI-6 | Window-level | All phases | KNN | 0 | 1097 | 0 | 1249 |
| STAI-6 | Participant-phase majority vote | All phases | KNN | 0 | 20 | 0 | 16 |
| STAI-6 | Window-level | All phases | LDA | 0 | 1097 | 0 | 1249 |
| STAI-6 | Participant-phase majority vote | All phases | LDA | 0 | 20 | 0 | 16 |
| STAI-6 | Window-level | All phases | Random Forest | 270 | 827 | 431 | 818 |
| STAI-6 | Participant-phase majority vote | All phases | Random Forest | 4 | 16 | 4 | 12 |
| STAI-6 | Window-level | All phases | SVM (RBF) | 1097 | 0 | 1249 | 0 |
| STAI-6 | Participant-phase majority vote | All phases | SVM (RBF) | 20 | 0 | 16 | 0 |
| STAI-6 | Window-level | All phases | SVM (Linear) | 0 | 1097 | 0 | 1249 |
| STAI-6 | Participant-phase majority vote | All phases | SVM (Linear) | 0 | 20 | 0 | 16 |
| STAI-6 | Window-level | All phases | XGBoost | 624 | 473 | 816 | 433 |
| STAI-6 | Participant-phase majority vote | All phases | XGBoost | 13 | 7 | 10 | 6 |
| STAI-6 | Window-level | Phase 1 | KNN | 0 | 502 | 0 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 1 | KNN | 0 | 12 | 0 | 0 |
| STAI-6 | Window-level | Phase 1 | LDA | 0 | 502 | 0 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 1 | LDA | 0 | 12 | 0 | 0 |
| STAI-6 | Window-level | Phase 1 | Random Forest | 182 | 320 | 0 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 1 | Random Forest | 4 | 8 | 0 | 0 |
| STAI-6 | Window-level | Phase 1 | SVM (RBF) | 502 | 0 | 0 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 1 | SVM (RBF) | 12 | 0 | 0 | 0 |
| STAI-6 | Window-level | Phase 1 | SVM (Linear) | 0 | 502 | 0 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 1 | SVM (Linear) | 0 | 12 | 0 | 0 |
| STAI-6 | Window-level | Phase 1 | XGBoost | 315 | 187 | 0 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 1 | XGBoost | 9 | 3 | 0 | 0 |
| STAI-6 | Window-level | Phase 2 | KNN | 0 | 516 | 0 | 1098 |
| STAI-6 | Participant-phase majority vote | Phase 2 | KNN | 0 | 4 | 0 | 8 |
| STAI-6 | Window-level | Phase 2 | LDA | 0 | 516 | 0 | 1098 |
| STAI-6 | Participant-phase majority vote | Phase 2 | LDA | 0 | 4 | 0 | 8 |
| STAI-6 | Window-level | Phase 2 | Random Forest | 87 | 429 | 391 | 707 |
| STAI-6 | Participant-phase majority vote | Phase 2 | Random Forest | 0 | 4 | 2 | 6 |
| STAI-6 | Window-level | Phase 2 | SVM (RBF) | 516 | 0 | 1098 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 2 | SVM (RBF) | 4 | 0 | 8 | 0 |
| STAI-6 | Window-level | Phase 2 | SVM (Linear) | 0 | 516 | 0 | 1098 |
| STAI-6 | Participant-phase majority vote | Phase 2 | SVM (Linear) | 0 | 4 | 0 | 8 |
| STAI-6 | Window-level | Phase 2 | XGBoost | 271 | 245 | 745 | 353 |
| STAI-6 | Participant-phase majority vote | Phase 2 | XGBoost | 2 | 2 | 6 | 2 |
| STAI-6 | Window-level | Phase 3 | KNN | 0 | 79 | 0 | 151 |
| STAI-6 | Participant-phase majority vote | Phase 3 | KNN | 0 | 4 | 0 | 8 |
| STAI-6 | Window-level | Phase 3 | LDA | 0 | 79 | 0 | 151 |
| STAI-6 | Participant-phase majority vote | Phase 3 | LDA | 0 | 4 | 0 | 8 |
| STAI-6 | Window-level | Phase 3 | Random Forest | 1 | 78 | 40 | 111 |
| STAI-6 | Participant-phase majority vote | Phase 3 | Random Forest | 0 | 4 | 2 | 6 |
| STAI-6 | Window-level | Phase 3 | SVM (RBF) | 79 | 0 | 151 | 0 |
| STAI-6 | Participant-phase majority vote | Phase 3 | SVM (RBF) | 4 | 0 | 8 | 0 |
| STAI-6 | Window-level | Phase 3 | SVM (Linear) | 0 | 79 | 0 | 151 |
| STAI-6 | Participant-phase majority vote | Phase 3 | SVM (Linear) | 0 | 4 | 0 | 8 |
| STAI-6 | Window-level | Phase 3 | XGBoost | 38 | 41 | 71 | 80 |
| STAI-6 | Participant-phase majority vote | Phase 3 | XGBoost | 2 | 2 | 4 | 4 |
| STAI-20 | Window-level | All phases | KNN | 0 | 1241 | 0 | 1105 |
| STAI-20 | Participant-phase majority vote | All phases | KNN | 0 | 22 | 0 | 14 |
| STAI-20 | Window-level | All phases | LDA | 0 | 1241 | 0 | 1105 |
| STAI-20 | Participant-phase majority vote | All phases | LDA | 0 | 22 | 0 | 14 |
| STAI-20 | Window-level | All phases | Random Forest | 402 | 839 | 299 | 806 |
| STAI-20 | Participant-phase majority vote | All phases | Random Forest | 6 | 16 | 2 | 12 |
| STAI-20 | Window-level | All phases | SVM (RBF) | 1241 | 0 | 1105 | 0 |
| STAI-20 | Participant-phase majority vote | All phases | SVM (RBF) | 22 | 0 | 14 | 0 |
| STAI-20 | Window-level | All phases | SVM (Linear) | 0 | 1241 | 0 | 1105 |
| STAI-20 | Participant-phase majority vote | All phases | SVM (Linear) | 0 | 22 | 0 | 14 |
| STAI-20 | Window-level | All phases | XGBoost | 765 | 476 | 675 | 430 |
| STAI-20 | Participant-phase majority vote | All phases | XGBoost | 15 | 7 | 8 | 6 |
| STAI-20 | Window-level | Phase 1 | KNN | 0 | 502 | 0 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 1 | KNN | 0 | 12 | 0 | 0 |
| STAI-20 | Window-level | Phase 1 | LDA | 0 | 502 | 0 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 1 | LDA | 0 | 12 | 0 | 0 |
| STAI-20 | Window-level | Phase 1 | Random Forest | 182 | 320 | 0 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 1 | Random Forest | 4 | 8 | 0 | 0 |
| STAI-20 | Window-level | Phase 1 | SVM (RBF) | 502 | 0 | 0 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 1 | SVM (RBF) | 12 | 0 | 0 | 0 |
| STAI-20 | Window-level | Phase 1 | SVM (Linear) | 0 | 502 | 0 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 1 | SVM (Linear) | 0 | 12 | 0 | 0 |
| STAI-20 | Window-level | Phase 1 | XGBoost | 315 | 187 | 0 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 1 | XGBoost | 9 | 3 | 0 | 0 |
| STAI-20 | Window-level | Phase 2 | KNN | 0 | 651 | 0 | 963 |
| STAI-20 | Participant-phase majority vote | Phase 2 | KNN | 0 | 5 | 0 | 7 |
| STAI-20 | Window-level | Phase 2 | LDA | 0 | 651 | 0 | 963 |
| STAI-20 | Participant-phase majority vote | Phase 2 | LDA | 0 | 5 | 0 | 7 |
| STAI-20 | Window-level | Phase 2 | Random Forest | 214 | 437 | 264 | 699 |
| STAI-20 | Participant-phase majority vote | Phase 2 | Random Forest | 1 | 4 | 1 | 6 |
| STAI-20 | Window-level | Phase 2 | SVM (RBF) | 651 | 0 | 963 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 2 | SVM (RBF) | 5 | 0 | 7 | 0 |
| STAI-20 | Window-level | Phase 2 | SVM (Linear) | 0 | 651 | 0 | 963 |
| STAI-20 | Participant-phase majority vote | Phase 2 | SVM (Linear) | 0 | 5 | 0 | 7 |
| STAI-20 | Window-level | Phase 2 | XGBoost | 403 | 248 | 613 | 350 |
| STAI-20 | Participant-phase majority vote | Phase 2 | XGBoost | 3 | 2 | 5 | 2 |
| STAI-20 | Window-level | Phase 3 | KNN | 0 | 88 | 0 | 142 |
| STAI-20 | Participant-phase majority vote | Phase 3 | KNN | 0 | 5 | 0 | 7 |
| STAI-20 | Window-level | Phase 3 | LDA | 0 | 88 | 0 | 142 |
| STAI-20 | Participant-phase majority vote | Phase 3 | LDA | 0 | 5 | 0 | 7 |
| STAI-20 | Window-level | Phase 3 | Random Forest | 6 | 82 | 35 | 107 |
| STAI-20 | Participant-phase majority vote | Phase 3 | Random Forest | 1 | 4 | 1 | 6 |
| STAI-20 | Window-level | Phase 3 | SVM (RBF) | 88 | 0 | 142 | 0 |
| STAI-20 | Participant-phase majority vote | Phase 3 | SVM (RBF) | 5 | 0 | 7 | 0 |
| STAI-20 | Window-level | Phase 3 | SVM (Linear) | 0 | 88 | 0 | 142 |
| STAI-20 | Participant-phase majority vote | Phase 3 | SVM (Linear) | 0 | 5 | 0 | 7 |
| STAI-20 | Window-level | Phase 3 | XGBoost | 47 | 41 | 62 | 80 |
| STAI-20 | Participant-phase majority vote | Phase 3 | XGBoost | 3 | 2 | 3 | 4 |


## Scheme B-style macro-subject window accuracy (all 48 results)

| Target | Phase | Model | N subjects | N windows | Pooled accuracy | Mean subject accuracy |
| --- | --- | --- | --- | --- | --- | --- |
| STAI-6 | All phases | KNN | 12 | 2346 | 0.5324 | 0.5316 |
| STAI-6 | All phases | LDA | 12 | 2346 | 0.5324 | 0.5316 |
| STAI-6 | All phases | Random Forest | 12 | 2346 | 0.4638 | 0.4681 |
| STAI-6 | All phases | SVM (RBF) | 12 | 2346 | 0.4676 | 0.4684 |
| STAI-6 | All phases | SVM (Linear) | 12 | 2346 | 0.5324 | 0.5316 |
| STAI-6 | All phases | XGBoost | 12 | 2346 | 0.4506 | 0.4455 |
| STAI-6 | Phase 1 | KNN | 12 | 502 | 0.0000 | 0.0000 |
| STAI-6 | Phase 1 | LDA | 12 | 502 | 0.0000 | 0.0000 |
| STAI-6 | Phase 1 | Random Forest | 12 | 502 | 0.3625 | 0.3729 |
| STAI-6 | Phase 1 | SVM (RBF) | 12 | 502 | 1.0000 | 1.0000 |
| STAI-6 | Phase 1 | SVM (Linear) | 12 | 502 | 0.0000 | 0.0000 |
| STAI-6 | Phase 1 | XGBoost | 12 | 502 | 0.6275 | 0.6640 |
| STAI-6 | Phase 2 | KNN | 12 | 1614 | 0.6803 | 0.6667 |
| STAI-6 | Phase 2 | LDA | 12 | 1614 | 0.6803 | 0.6667 |
| STAI-6 | Phase 2 | Random Forest | 12 | 1614 | 0.4919 | 0.4833 |
| STAI-6 | Phase 2 | SVM (RBF) | 12 | 1614 | 0.3197 | 0.3333 |
| STAI-6 | Phase 2 | SVM (Linear) | 12 | 1614 | 0.6803 | 0.6667 |
| STAI-6 | Phase 2 | XGBoost | 12 | 1614 | 0.3866 | 0.3826 |
| STAI-6 | Phase 3 | KNN | 12 | 230 | 0.6565 | 0.6667 |
| STAI-6 | Phase 3 | LDA | 12 | 230 | 0.6565 | 0.6667 |
| STAI-6 | Phase 3 | Random Forest | 12 | 230 | 0.4870 | 0.5693 |
| STAI-6 | Phase 3 | SVM (RBF) | 12 | 230 | 0.3435 | 0.3333 |
| STAI-6 | Phase 3 | SVM (Linear) | 12 | 230 | 0.6565 | 0.6667 |
| STAI-6 | Phase 3 | XGBoost | 12 | 230 | 0.5130 | 0.3730 |
| STAI-20 | All phases | KNN | 12 | 2346 | 0.4710 | 0.4653 |
| STAI-20 | All phases | LDA | 12 | 2346 | 0.4710 | 0.4653 |
| STAI-20 | All phases | Random Forest | 12 | 2346 | 0.5149 | 0.5234 |
| STAI-20 | All phases | SVM (RBF) | 12 | 2346 | 0.5290 | 0.5347 |
| STAI-20 | All phases | SVM (Linear) | 12 | 2346 | 0.4710 | 0.4653 |
| STAI-20 | All phases | XGBoost | 12 | 2346 | 0.5094 | 0.5091 |
| STAI-20 | Phase 1 | KNN | 12 | 502 | 0.0000 | 0.0000 |
| STAI-20 | Phase 1 | LDA | 12 | 502 | 0.0000 | 0.0000 |
| STAI-20 | Phase 1 | Random Forest | 12 | 502 | 0.3625 | 0.3729 |
| STAI-20 | Phase 1 | SVM (RBF) | 12 | 502 | 1.0000 | 1.0000 |
| STAI-20 | Phase 1 | SVM (Linear) | 12 | 502 | 0.0000 | 0.0000 |
| STAI-20 | Phase 1 | XGBoost | 12 | 502 | 0.6275 | 0.6640 |
| STAI-20 | Phase 2 | KNN | 12 | 1614 | 0.5967 | 0.5833 |
| STAI-20 | Phase 2 | LDA | 12 | 1614 | 0.5967 | 0.5833 |
| STAI-20 | Phase 2 | Random Forest | 12 | 1614 | 0.5657 | 0.5568 |
| STAI-20 | Phase 2 | SVM (RBF) | 12 | 1614 | 0.4033 | 0.4167 |
| STAI-20 | Phase 2 | SVM (Linear) | 12 | 1614 | 0.5967 | 0.5833 |
| STAI-20 | Phase 2 | XGBoost | 12 | 1614 | 0.4665 | 0.4622 |
| STAI-20 | Phase 3 | KNN | 12 | 230 | 0.6174 | 0.5833 |
| STAI-20 | Phase 3 | LDA | 12 | 230 | 0.6174 | 0.5833 |
| STAI-20 | Phase 3 | Random Forest | 12 | 230 | 0.4913 | 0.5785 |
| STAI-20 | Phase 3 | SVM (RBF) | 12 | 230 | 0.3826 | 0.4167 |
| STAI-20 | Phase 3 | SVM (Linear) | 12 | 230 | 0.6174 | 0.5833 |
| STAI-20 | Phase 3 | XGBoost | 12 | 230 | 0.5522 | 0.4563 |


## Per-participant window accuracy by target, phase, and model (96 rows)

| Target | Phase | Participant | N windows | KNN | LDA | Random Forest | SVM (RBF) | SVM (Linear) | XGBoost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STAI-20 | All phases | FP_c360cbc2 | 187 | 0.7861 | 0.7861 | 0.6845 | 0.2139 | 0.7861 | 0.6791 |
| STAI-20 | All phases | adwa | 157 | 0.0000 | 0.0000 | 0.0637 | 1.0000 | 0.0000 | 0.3822 |
| STAI-20 | All phases | adwama | 187 | 0.9091 | 0.9091 | 0.9412 | 0.0909 | 0.9091 | 0.4278 |
| STAI-20 | All phases | ajiw | 185 | 0.0000 | 0.0000 | 0.3351 | 1.0000 | 0.0000 | 0.6216 |
| STAI-20 | All phases | apadmai | 181 | 0.0000 | 0.0000 | 0.8453 | 1.0000 | 0.0000 | 0.9227 |
| STAI-20 | All phases | astrid | 181 | 0.0000 | 0.0000 | 0.2762 | 1.0000 | 0.0000 | 0.4917 |
| STAI-20 | All phases | denindra2 | 190 | 0.7316 | 0.7316 | 0.5053 | 0.2684 | 0.7316 | 0.3474 |
| STAI-20 | All phases | harun | 177 | 0.8136 | 0.8136 | 0.6497 | 0.1864 | 0.8136 | 0.4802 |
| STAI-20 | All phases | herdy | 242 | 0.8306 | 0.8306 | 0.3471 | 0.1694 | 0.8306 | 0.5207 |
| STAI-20 | All phases | lisbet | 257 | 0.0000 | 0.0000 | 0.1012 | 1.0000 | 0.0000 | 0.5837 |
| STAI-20 | All phases | peteraw | 197 | 0.7614 | 0.7614 | 0.7360 | 0.2386 | 0.7614 | 0.4569 |
| STAI-20 | All phases | rakhar | 205 | 0.7512 | 0.7512 | 0.7951 | 0.2488 | 0.7512 | 0.1951 |
| STAI-20 | Phase 1 | FP_c360cbc2 | 40 | 0.0000 | 0.0000 | 0.6750 | 1.0000 | 0.0000 | 1.0000 |
| STAI-20 | Phase 1 | adwa | 34 | 0.0000 | 0.0000 | 0.2941 | 1.0000 | 0.0000 | 0.7353 |
| STAI-20 | Phase 1 | adwama | 17 | 0.0000 | 0.0000 | 0.3529 | 1.0000 | 0.0000 | 1.0000 |
| STAI-20 | Phase 1 | ajiw | 42 | 0.0000 | 0.0000 | 0.6429 | 1.0000 | 0.0000 | 0.5476 |
| STAI-20 | Phase 1 | apadmai | 37 | 0.0000 | 0.0000 | 0.5676 | 1.0000 | 0.0000 | 0.7027 |
| STAI-20 | Phase 1 | astrid | 36 | 0.0000 | 0.0000 | 0.2500 | 1.0000 | 0.0000 | 0.6944 |
| STAI-20 | Phase 1 | denindra2 | 51 | 0.0000 | 0.0000 | 0.2157 | 1.0000 | 0.0000 | 0.5490 |
| STAI-20 | Phase 1 | harun | 33 | 0.0000 | 0.0000 | 0.0909 | 1.0000 | 0.0000 | 0.3636 |
| STAI-20 | Phase 1 | herdy | 41 | 0.0000 | 0.0000 | 0.5122 | 1.0000 | 0.0000 | 0.8780 |
| STAI-20 | Phase 1 | lisbet | 73 | 0.0000 | 0.0000 | 0.1918 | 1.0000 | 0.0000 | 0.4384 |
| STAI-20 | Phase 1 | peteraw | 47 | 0.0000 | 0.0000 | 0.4468 | 1.0000 | 0.0000 | 0.7447 |
| STAI-20 | Phase 1 | rakhar | 51 | 0.0000 | 0.0000 | 0.2353 | 1.0000 | 0.0000 | 0.3137 |
| STAI-20 | Phase 2 | FP_c360cbc2 | 131 | 1.0000 | 1.0000 | 0.6641 | 0.0000 | 1.0000 | 0.5878 |
| STAI-20 | Phase 2 | adwa | 108 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.2130 |
| STAI-20 | Phase 2 | adwama | 143 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.3007 |
| STAI-20 | Phase 2 | ajiw | 132 | 0.0000 | 0.0000 | 0.2576 | 1.0000 | 0.0000 | 0.6970 |
| STAI-20 | Phase 2 | apadmai | 135 | 0.0000 | 0.0000 | 0.9407 | 1.0000 | 0.0000 | 0.9778 |
| STAI-20 | Phase 2 | astrid | 120 | 0.0000 | 0.0000 | 0.3417 | 1.0000 | 0.0000 | 0.4083 |
| STAI-20 | Phase 2 | denindra2 | 126 | 1.0000 | 1.0000 | 0.5714 | 0.0000 | 1.0000 | 0.3016 |
| STAI-20 | Phase 2 | harun | 133 | 1.0000 | 1.0000 | 0.7594 | 0.0000 | 1.0000 | 0.5038 |
| STAI-20 | Phase 2 | herdy | 144 | 1.0000 | 1.0000 | 0.2708 | 0.0000 | 1.0000 | 0.3194 |
| STAI-20 | Phase 2 | lisbet | 156 | 0.0000 | 0.0000 | 0.0769 | 1.0000 | 0.0000 | 0.6859 |
| STAI-20 | Phase 2 | peteraw | 144 | 1.0000 | 1.0000 | 0.8194 | 0.0000 | 1.0000 | 0.3819 |
| STAI-20 | Phase 2 | rakhar | 142 | 1.0000 | 1.0000 | 0.9789 | 0.0000 | 1.0000 | 0.1690 |
| STAI-20 | Phase 3 | FP_c360cbc2 | 16 | 1.0000 | 1.0000 | 0.8750 | 0.0000 | 1.0000 | 0.6250 |
| STAI-20 | Phase 3 | adwa | 15 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.8000 |
| STAI-20 | Phase 3 | adwama | 27 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.7407 |
| STAI-20 | Phase 3 | ajiw | 11 | 0.0000 | 0.0000 | 0.0909 | 1.0000 | 0.0000 | 0.0000 |
| STAI-20 | Phase 3 | apadmai | 9 | 0.0000 | 0.0000 | 0.5556 | 1.0000 | 0.0000 | 1.0000 |
| STAI-20 | Phase 3 | astrid | 25 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.6000 |
| STAI-20 | Phase 3 | denindra2 | 13 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |
| STAI-20 | Phase 3 | harun | 11 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5455 |
| STAI-20 | Phase 3 | herdy | 57 | 1.0000 | 1.0000 | 0.4211 | 0.0000 | 1.0000 | 0.7719 |
| STAI-20 | Phase 3 | lisbet | 28 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.3929 |
| STAI-20 | Phase 3 | peteraw | 6 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |
| STAI-20 | Phase 3 | rakhar | 12 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |
| STAI-6 | All phases | FP_c360cbc2 | 187 | 0.7861 | 0.7861 | 0.6845 | 0.2139 | 0.7861 | 0.6791 |
| STAI-6 | All phases | adwa | 157 | 0.0000 | 0.0000 | 0.0637 | 1.0000 | 0.0000 | 0.3822 |
| STAI-6 | All phases | adwama | 187 | 0.9091 | 0.9091 | 0.9412 | 0.0909 | 0.9091 | 0.4278 |
| STAI-6 | All phases | ajiw | 185 | 0.0000 | 0.0000 | 0.3351 | 1.0000 | 0.0000 | 0.6216 |
| STAI-6 | All phases | apadmai | 181 | 0.7956 | 0.7956 | 0.1823 | 0.2044 | 0.7956 | 0.1602 |
| STAI-6 | All phases | astrid | 181 | 0.0000 | 0.0000 | 0.2762 | 1.0000 | 0.0000 | 0.4917 |
| STAI-6 | All phases | denindra2 | 190 | 0.7316 | 0.7316 | 0.5053 | 0.2684 | 0.7316 | 0.3474 |
| STAI-6 | All phases | harun | 177 | 0.8136 | 0.8136 | 0.6497 | 0.1864 | 0.8136 | 0.4802 |
| STAI-6 | All phases | herdy | 242 | 0.8306 | 0.8306 | 0.3471 | 0.1694 | 0.8306 | 0.5207 |
| STAI-6 | All phases | lisbet | 257 | 0.0000 | 0.0000 | 0.1012 | 1.0000 | 0.0000 | 0.5837 |
| STAI-6 | All phases | peteraw | 197 | 0.7614 | 0.7614 | 0.7360 | 0.2386 | 0.7614 | 0.4569 |
| STAI-6 | All phases | rakhar | 205 | 0.7512 | 0.7512 | 0.7951 | 0.2488 | 0.7512 | 0.1951 |
| STAI-6 | Phase 1 | FP_c360cbc2 | 40 | 0.0000 | 0.0000 | 0.6750 | 1.0000 | 0.0000 | 1.0000 |
| STAI-6 | Phase 1 | adwa | 34 | 0.0000 | 0.0000 | 0.2941 | 1.0000 | 0.0000 | 0.7353 |
| STAI-6 | Phase 1 | adwama | 17 | 0.0000 | 0.0000 | 0.3529 | 1.0000 | 0.0000 | 1.0000 |
| STAI-6 | Phase 1 | ajiw | 42 | 0.0000 | 0.0000 | 0.6429 | 1.0000 | 0.0000 | 0.5476 |
| STAI-6 | Phase 1 | apadmai | 37 | 0.0000 | 0.0000 | 0.5676 | 1.0000 | 0.0000 | 0.7027 |
| STAI-6 | Phase 1 | astrid | 36 | 0.0000 | 0.0000 | 0.2500 | 1.0000 | 0.0000 | 0.6944 |
| STAI-6 | Phase 1 | denindra2 | 51 | 0.0000 | 0.0000 | 0.2157 | 1.0000 | 0.0000 | 0.5490 |
| STAI-6 | Phase 1 | harun | 33 | 0.0000 | 0.0000 | 0.0909 | 1.0000 | 0.0000 | 0.3636 |
| STAI-6 | Phase 1 | herdy | 41 | 0.0000 | 0.0000 | 0.5122 | 1.0000 | 0.0000 | 0.8780 |
| STAI-6 | Phase 1 | lisbet | 73 | 0.0000 | 0.0000 | 0.1918 | 1.0000 | 0.0000 | 0.4384 |
| STAI-6 | Phase 1 | peteraw | 47 | 0.0000 | 0.0000 | 0.4468 | 1.0000 | 0.0000 | 0.7447 |
| STAI-6 | Phase 1 | rakhar | 51 | 0.0000 | 0.0000 | 0.2353 | 1.0000 | 0.0000 | 0.3137 |
| STAI-6 | Phase 2 | FP_c360cbc2 | 131 | 1.0000 | 1.0000 | 0.6641 | 0.0000 | 1.0000 | 0.5878 |
| STAI-6 | Phase 2 | adwa | 108 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.2130 |
| STAI-6 | Phase 2 | adwama | 143 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.3007 |
| STAI-6 | Phase 2 | ajiw | 132 | 0.0000 | 0.0000 | 0.2576 | 1.0000 | 0.0000 | 0.6970 |
| STAI-6 | Phase 2 | apadmai | 135 | 1.0000 | 1.0000 | 0.0593 | 0.0000 | 1.0000 | 0.0222 |
| STAI-6 | Phase 2 | astrid | 120 | 0.0000 | 0.0000 | 0.3417 | 1.0000 | 0.0000 | 0.4083 |
| STAI-6 | Phase 2 | denindra2 | 126 | 1.0000 | 1.0000 | 0.5714 | 0.0000 | 1.0000 | 0.3016 |
| STAI-6 | Phase 2 | harun | 133 | 1.0000 | 1.0000 | 0.7594 | 0.0000 | 1.0000 | 0.5038 |
| STAI-6 | Phase 2 | herdy | 144 | 1.0000 | 1.0000 | 0.2708 | 0.0000 | 1.0000 | 0.3194 |
| STAI-6 | Phase 2 | lisbet | 156 | 0.0000 | 0.0000 | 0.0769 | 1.0000 | 0.0000 | 0.6859 |
| STAI-6 | Phase 2 | peteraw | 144 | 1.0000 | 1.0000 | 0.8194 | 0.0000 | 1.0000 | 0.3819 |
| STAI-6 | Phase 2 | rakhar | 142 | 1.0000 | 1.0000 | 0.9789 | 0.0000 | 1.0000 | 0.1690 |
| STAI-6 | Phase 3 | FP_c360cbc2 | 16 | 1.0000 | 1.0000 | 0.8750 | 0.0000 | 1.0000 | 0.6250 |
| STAI-6 | Phase 3 | adwa | 15 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.8000 |
| STAI-6 | Phase 3 | adwama | 27 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.7407 |
| STAI-6 | Phase 3 | ajiw | 11 | 0.0000 | 0.0000 | 0.0909 | 1.0000 | 0.0000 | 0.0000 |
| STAI-6 | Phase 3 | apadmai | 9 | 1.0000 | 1.0000 | 0.4444 | 0.0000 | 1.0000 | 0.0000 |
| STAI-6 | Phase 3 | astrid | 25 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.6000 |
| STAI-6 | Phase 3 | denindra2 | 13 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |
| STAI-6 | Phase 3 | harun | 11 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.5455 |
| STAI-6 | Phase 3 | herdy | 57 | 1.0000 | 1.0000 | 0.4211 | 0.0000 | 1.0000 | 0.7719 |
| STAI-6 | Phase 3 | lisbet | 28 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.3929 |
| STAI-6 | Phase 3 | peteraw | 6 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |
| STAI-6 | Phase 3 | rakhar | 12 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |


## Participant-phase majority-vote predictions and window vote fractions (72 target ? participant ? phase rows)

| Target | Participant | Phase | Phase name | Truth period | True class | N windows | KNN vote | KNN class-1 fraction | LDA vote | LDA class-1 fraction | Random Forest vote | Random Forest class-1 fraction | SVM (RBF) vote | SVM (RBF) class-1 fraction | SVM (Linear) vote | SVM (Linear) class-1 fraction | XGBoost vote | XGBoost class-1 fraction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STAI-20 | FP_c360cbc2 | 1 | Phase 1 | pre | 0 | 40 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.3250 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-20 | FP_c360cbc2 | 2 | Phase 2 | post | 1 | 131 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.6641 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5878 |
| STAI-20 | FP_c360cbc2 | 3 | Phase 3 | post | 1 | 16 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.8750 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6250 |
| STAI-20 | adwa | 1 | Phase 1 | pre | 0 | 34 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7059 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2647 |
| STAI-20 | adwa | 2 | Phase 2 | post | 0 | 108 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.7870 |
| STAI-20 | adwa | 3 | Phase 3 | post | 0 | 15 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2000 |
| STAI-20 | adwama | 1 | Phase 1 | pre | 0 | 17 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.6471 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-20 | adwama | 2 | Phase 2 | post | 1 | 143 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3007 |
| STAI-20 | adwama | 3 | Phase 3 | post | 1 | 27 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.7407 |
| STAI-20 | ajiw | 1 | Phase 1 | pre | 0 | 42 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.3571 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.4524 |
| STAI-20 | ajiw | 2 | Phase 2 | post | 0 | 132 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7424 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3030 |
| STAI-20 | ajiw | 3 | Phase 3 | post | 0 | 11 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9091 | 0 | 0.0000 | 1 | 1.0000 | 1 | 1.0000 |
| STAI-20 | apadmai | 1 | Phase 1 | pre | 0 | 37 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4324 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2973 |
| STAI-20 | apadmai | 2 | Phase 2 | post | 0 | 135 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0593 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0222 |
| STAI-20 | apadmai | 3 | Phase 3 | post | 0 | 9 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4444 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-20 | astrid | 1 | Phase 1 | pre | 0 | 36 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7500 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3056 |
| STAI-20 | astrid | 2 | Phase 2 | post | 0 | 120 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.6583 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5917 |
| STAI-20 | astrid | 3 | Phase 3 | post | 0 | 25 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.4000 |
| STAI-20 | denindra2 | 1 | Phase 1 | pre | 0 | 51 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7843 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.4510 |
| STAI-20 | denindra2 | 2 | Phase 2 | post | 1 | 126 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.5714 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3016 |
| STAI-20 | denindra2 | 3 | Phase 3 | post | 1 | 13 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-20 | harun | 1 | Phase 1 | pre | 0 | 33 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9091 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6364 |
| STAI-20 | harun | 2 | Phase 2 | post | 1 | 133 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7594 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5038 |
| STAI-20 | harun | 3 | Phase 3 | post | 1 | 11 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5455 |
| STAI-20 | herdy | 1 | Phase 1 | pre | 0 | 41 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4878 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.1220 |
| STAI-20 | herdy | 2 | Phase 2 | post | 1 | 144 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.2708 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3194 |
| STAI-20 | herdy | 3 | Phase 3 | post | 1 | 57 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4211 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.7719 |
| STAI-20 | lisbet | 1 | Phase 1 | pre | 0 | 73 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.8082 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5616 |
| STAI-20 | lisbet | 2 | Phase 2 | post | 0 | 156 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9231 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3141 |
| STAI-20 | lisbet | 3 | Phase 3 | post | 0 | 28 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6071 |
| STAI-20 | peteraw | 1 | Phase 1 | pre | 0 | 47 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.5532 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2553 |
| STAI-20 | peteraw | 2 | Phase 2 | post | 1 | 144 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.8194 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3819 |
| STAI-20 | peteraw | 3 | Phase 3 | post | 1 | 6 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-20 | rakhar | 1 | Phase 1 | pre | 0 | 51 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7647 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6863 |
| STAI-20 | rakhar | 2 | Phase 2 | post | 1 | 142 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9789 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.1690 |
| STAI-20 | rakhar | 3 | Phase 3 | post | 1 | 12 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-6 | FP_c360cbc2 | 1 | Phase 1 | pre | 0 | 40 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.3250 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-6 | FP_c360cbc2 | 2 | Phase 2 | post | 1 | 131 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.6641 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5878 |
| STAI-6 | FP_c360cbc2 | 3 | Phase 3 | post | 1 | 16 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.8750 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6250 |
| STAI-6 | adwa | 1 | Phase 1 | pre | 0 | 34 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7059 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2647 |
| STAI-6 | adwa | 2 | Phase 2 | post | 0 | 108 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.7870 |
| STAI-6 | adwa | 3 | Phase 3 | post | 0 | 15 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2000 |
| STAI-6 | adwama | 1 | Phase 1 | pre | 0 | 17 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.6471 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-6 | adwama | 2 | Phase 2 | post | 1 | 143 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3007 |
| STAI-6 | adwama | 3 | Phase 3 | post | 1 | 27 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.7407 |
| STAI-6 | ajiw | 1 | Phase 1 | pre | 0 | 42 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.3571 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.4524 |
| STAI-6 | ajiw | 2 | Phase 2 | post | 0 | 132 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7424 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3030 |
| STAI-6 | ajiw | 3 | Phase 3 | post | 0 | 11 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9091 | 0 | 0.0000 | 1 | 1.0000 | 1 | 1.0000 |
| STAI-6 | apadmai | 1 | Phase 1 | pre | 0 | 37 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4324 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2973 |
| STAI-6 | apadmai | 2 | Phase 2 | post | 1 | 135 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0593 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0222 |
| STAI-6 | apadmai | 3 | Phase 3 | post | 1 | 9 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4444 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-6 | astrid | 1 | Phase 1 | pre | 0 | 36 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7500 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3056 |
| STAI-6 | astrid | 2 | Phase 2 | post | 0 | 120 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.6583 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5917 |
| STAI-6 | astrid | 3 | Phase 3 | post | 0 | 25 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.4000 |
| STAI-6 | denindra2 | 1 | Phase 1 | pre | 0 | 51 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7843 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.4510 |
| STAI-6 | denindra2 | 2 | Phase 2 | post | 1 | 126 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.5714 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3016 |
| STAI-6 | denindra2 | 3 | Phase 3 | post | 1 | 13 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-6 | harun | 1 | Phase 1 | pre | 0 | 33 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9091 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6364 |
| STAI-6 | harun | 2 | Phase 2 | post | 1 | 133 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7594 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5038 |
| STAI-6 | harun | 3 | Phase 3 | post | 1 | 11 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5455 |
| STAI-6 | herdy | 1 | Phase 1 | pre | 0 | 41 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4878 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.1220 |
| STAI-6 | herdy | 2 | Phase 2 | post | 1 | 144 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.2708 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3194 |
| STAI-6 | herdy | 3 | Phase 3 | post | 1 | 57 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.4211 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.7719 |
| STAI-6 | lisbet | 1 | Phase 1 | pre | 0 | 73 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.8082 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.5616 |
| STAI-6 | lisbet | 2 | Phase 2 | post | 0 | 156 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9231 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3141 |
| STAI-6 | lisbet | 3 | Phase 3 | post | 0 | 28 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6071 |
| STAI-6 | peteraw | 1 | Phase 1 | pre | 0 | 47 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.5532 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.2553 |
| STAI-6 | peteraw | 2 | Phase 2 | post | 1 | 144 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.8194 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.3819 |
| STAI-6 | peteraw | 3 | Phase 3 | post | 1 | 6 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |
| STAI-6 | rakhar | 1 | Phase 1 | pre | 0 | 51 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.7647 | 0 | 0.0000 | 1 | 1.0000 | 1 | 0.6863 |
| STAI-6 | rakhar | 2 | Phase 2 | post | 1 | 142 | 1 | 1.0000 | 1 | 1.0000 | 1 | 0.9789 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.1690 |
| STAI-6 | rakhar | 3 | Phase 3 | post | 1 | 12 | 1 | 1.0000 | 1 | 1.0000 | 1 | 1.0000 | 0 | 0.0000 | 1 | 1.0000 | 0 | 0.0000 |


## Complete generated CSV inventory

| CSV output | Rows | Columns |
| --- | --- | --- |
| pebl_stai_ground_truths.csv | 14 | 9 |
| subject_phase_boundaries.csv | 14 | 9 |
| phase_window_filter_summary.csv | 14 | 12 |
| all_subjects_window_phase_filter_audit.csv | 3033 | 51 |
| all_subjects_predictions_with_stai_ground_truth.csv | 2346 | 51 |
| all_model_evaluation_metrics.csv | 96 | 16 |
| all_model_classification_reports.csv | 384 | 9 |
| all_model_confusion_matrices.csv | 96 | 9 |
| participant_level_model_predictions.csv | 432 | 10 |
| subject_macro_accuracy.csv | 48 | 7 |
| per_subject_window_accuracy.csv | 576 | 7 |

## Row-level output artifacts

The notebook's full per-window outputs are preserved in CSV rather than duplicated here:

- `Data/Primary Data/Evaluation/all_subjects_predictions_with_stai_ground_truth.csv` — included evaluation rows and predictions.
- `Data/Primary Data/Evaluation/all_subjects_window_phase_filter_audit.csv` — all candidate windows, phase-inclusion decisions, and exclusion reasons.
- `Data/Primary Data/Evaluation/subject_phase_boundaries.csv` — selected phase-boundary timestamps and elapsed-time intervals.

These are the canonical full-resolution records; the tables above summarize the notebook outputs in a readable form.

## TEMP 1/30 Hz retraining and A/B primary-data rerun

The TEMP target was changed from 1/5 Hz to exactly `Fraction(1, 30)` in a separate sliced-sensor WESAD training notebook. The new training data and six saved model artifacts are isolated under `Data/6th try/2class_F_S/Sliced_sensor_modals_TEMP_1_30/` and `Models/6th try/2class_F_S/Sliced_sensor_modals_TEMP_1_30/`; the previous 1/5 Hz model bundle remains separate.

Both primary-data variants now linearly interpolate TEMP onto a 30-second grid, without extrapolating beyond observed samples:

- A (existing ACC handling): `Reconstructed_TEMP_1_30/`, `Filtered_TEMP_1_30/`, `Windowed_TEMP_1_30/`, `Standardized_TEMP_1_30/`, and `Inference/TEMP_1_30/`.
- B (ACC PCHIP): `Reconstructed_ACC_PCHIP_TEMP_1_30/`, `Filtered_ACC_PCHIP_TEMP_1_30/`, `Windowed_ACC_PCHIP_TEMP_1_30/`, `Standardized_ACC_PCHIP_TEMP_1_30/`, and `Inference/ACC_PCHIP_TEMP_1_30/`.

The reconstructed files for all 14 participants have 30,000 ms TEMP spacing; each has 34–54 TEMP samples. The evaluation audit contains 3,033 candidate windows, 2,720 phase-contained windows, and 2,346 eligible accuracy windows after 374 invalid-EDA windows were removed. The existing participant exclusions (`dionisiuspa`, `risangd`) remain in effect.

| Variant | Model-ready eligible windows | STAI-6 window accuracy (RF / XGBoost) | STAI-20 window accuracy (RF / XGBoost) |
| --- | ---: | ---: | ---: |
| A: existing ACC handling | 48 / 2,346 | 0.4676 / 0.4668 | 0.5188 / 0.4906 |
| B: ACC PCHIP | 2,110 / 2,346 | 0.4714 / 0.4663 | 0.5175 / 0.4902 |

These are the notebook's all-phase, window-level metrics. **They include every eligible window regardless of `model_ready`**; predictions are also produced for incomplete rows. Thus the A/B scores are not a complete-feature-only comparison. B substantially increases complete-feature coverage, but 236 eligible windows remain not model-ready, mostly because EDA does not extend to those window boundaries. Use the `model_ready` flag when interpreting these scores.

| Variant | Target | Model | Accuracy | Balanced accuracy | Macro F1 |
| --- | --- | --- | ---: | ---: | ---: |
| A | STAI-6 | KNN | 0.5324 | 0.5000 | 0.3474 |
| A | STAI-6 | LDA | 0.5324 | 0.5000 | 0.3474 |
| A | STAI-6 | Random Forest | 0.4676 | 0.4544 | 0.4370 |
| A | STAI-6 | SVM (RBF) | 0.4676 | 0.5000 | 0.3186 |
| A | STAI-6 | SVM (Linear) | 0.5324 | 0.5000 | 0.3474 |
| A | STAI-6 | XGBoost | 0.4668 | 0.4601 | 0.4572 |
| A | STAI-20 | KNN | 0.4710 | 0.5000 | 0.3202 |
| A | STAI-20 | LDA | 0.4710 | 0.5000 | 0.3202 |
| A | STAI-20 | Random Forest | 0.5188 | 0.5305 | 0.5041 |
| A | STAI-20 | SVM (RBF) | 0.5290 | 0.5000 | 0.3460 |
| A | STAI-20 | SVM (Linear) | 0.4710 | 0.5000 | 0.3202 |
| A | STAI-20 | XGBoost | 0.4906 | 0.4964 | 0.4880 |
| B | STAI-6 | KNN | 0.5324 | 0.5000 | 0.3474 |
| B | STAI-6 | LDA | 0.5324 | 0.5000 | 0.3474 |
| B | STAI-6 | Random Forest | 0.4714 | 0.4581 | 0.4402 |
| B | STAI-6 | SVM (RBF) | 0.4676 | 0.5000 | 0.3186 |
| B | STAI-6 | SVM (Linear) | 0.5324 | 0.5000 | 0.3474 |
| B | STAI-6 | XGBoost | 0.4663 | 0.4599 | 0.4573 |
| B | STAI-20 | KNN | 0.4710 | 0.5000 | 0.3202 |
| B | STAI-20 | LDA | 0.4710 | 0.5000 | 0.3202 |
| B | STAI-20 | Random Forest | 0.5175 | 0.5294 | 0.5023 |
| B | STAI-20 | SVM (RBF) | 0.5290 | 0.5000 | 0.3460 |
| B | STAI-20 | SVM (Linear) | 0.4710 | 0.5000 | 0.3202 |
| B | STAI-20 | XGBoost | 0.4902 | 0.4958 | 0.4879 |

The metrics barely change between A and B despite the large increase in model-ready windows. This means the current evaluation output should not be read as evidence that complete-window features improved accuracy; a separate evaluation restricted to `model_ready=True` would be needed for that comparison.

Full evaluation CSVs are saved separately for each run:

- A: `Data/Primary Data/Evaluation/TEMP_1_30/`
- B: `Data/Primary Data/Evaluation/ACC_PCHIP_TEMP_1_30/`

Each directory contains the full metrics, classification reports, confusion matrices, phase/window audit, participant-level summaries, Scheme B-style macro-subject accuracy, and per-subject accuracy tables.

## STAI-increase-only subgroup evaluation

The evaluation notebooks now contain a second cell that excludes, for each STAI target independently, participants whose post score did not exceed their pre score. Such participants are removed from all phases. The original and 50%-overlap results are saved separately under `stai_increase_only/`; this does not overwrite the all-participant CSVs listed above.

For the A variant recorded in this note, the filtered window accuracy is 0.798 for both STAI-6 and STAI-20, while balanced accuracy is 0.500 for the top-accuracy KNN. The selected cohort's class-1 window prevalence is also 0.798, so the raw accuracy matches an always-class-1 prediction. For this reason, the increase should not be interpreted as a general model improvement. See the 2026-12-11 research note for the full A–E comparison, target-specific cohort sizes, balanced-accuracy results, and interpretation caveats.

Filtered artifacts for this A evaluation are in `Data/Primary Data/Evaluation/TEMP_1_30/stai_increase_only/`; the corresponding 50%-overlap A artifacts are in `Data/Primary Data/Evaluation/TEMP_1_30_WINDOW_SHIFT_50/stai_increase_only/`. The same subfolder pattern is used for the other A–E variant directories.

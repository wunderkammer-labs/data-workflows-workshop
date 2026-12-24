# Day 02 Knowledge Check

1. Why copy the source CSV into the inbox?
2. Why may ReplaceText standardize `cc-by-4.0` but leave a bare `CC BY` alone?
3. What causes the whole batch to go to quarantine?
4. What evidence lets you correct MF-0074?
5. How does provenance help you explain the two different routes for batch B?
6. Which files go to Day 3, and where do you keep the original bad batch?

## Answers

1. GetFile removes the inbox copy, so copying protects the source file.
2. The first spelling identifies the version. The second provides no evidence for choosing 4.0.
3. At least one data row has a final rights token outside the agreed list.
4. The partner confirms `Rights Reserved` for this specific record.
5. Follow each filename through the routing event and the corresponding PutFile destination. The original and the corrected file have different run records.
6. Use the clean collection, batch A and the corrected batch B. Keep the original batch B separately as quarantine evidence.

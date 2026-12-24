---- MODULE T ----
\* Many fair actions, and each condition is large. Every one of them had room for itself, but all of them together did not fit.
EXTENDS Integers, Sequences
VARIABLES at, box
vars == <<at, box>>
Sizes == <<3, 5, 2, 7, 4>>
Total(n) == IF n = 0 THEN 0 ELSE IF n = 1 THEN 3 ELSE IF n = 2 THEN 8 ELSE 8 + Sizes[n]
Init == at = 0 /\ box = <<>>
Put(k) == Len(box) < 2 /\ (box # <<>> => box[Len(box)] < k) /\ box' = Append(box, k) /\ UNCHANGED at
Go(n) == n \in (at + 1)..Total(Len(box)) /\ at' = n /\ UNCHANGED box
Progress == (\E k \in 1..2 : Put(k)) \/ (\E n \in 1..600 : Go(n))
Next == Progress
Spec == Init /\ [][Next]_vars /\ WF_vars(Progress) /\ \A i \in 1..30, j \in 1..5 : WF_vars(Progress /\ (at # i \/ Len(box) # j) /\ Total(Len(box')) < 100 + i)
Ends == <>(Len(box) > 1)
====

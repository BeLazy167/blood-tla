---- MODULE T ----
\* Many entries in the code, and a fairness condition with all of the steps in it. With a copy of the condition for each entry
\* the step was too large for the compiler, and the evaluator did every state.
EXTENDS Integers, Sequences
VARIABLES at, box, held
vars == <<at, box, held>>
Sizes == <<3, 5, 2, 7, 4>>
Total(n) == IF n = 0 THEN 0 ELSE IF n = 1 THEN 3 ELSE IF n = 2 THEN 8 ELSE 8 + Sizes[n]
Init == at = 0 /\ box = <<>> /\ held = [i \in 1..3 |-> 0]
Put(k) == Len(box) < 2 /\ (box # <<>> => box[Len(box)] < k) /\ box' = Append(box, k) /\ UNCHANGED <<at, held>>
Go(n) == n \in (at + 1)..Total(Len(box)) /\ at' = n /\ UNCHANGED <<box, held>>
Take(i, k) == held[i] = 0 /\ k <= Len(box) /\ box[k] = i /\ at > Sizes[k] /\ held' = [held EXCEPT ![i] = Sizes[box[k]]] /\ UNCHANGED <<at, box>>
Progress == \/ \E k \in 1..2 : Put(k)
            \/ \E n \in 1..70 : Go(n)
            \/ \E i \in 1..3, k \in 1..4 : Take(i, k)
Next == Progress \/ (at = 8 /\ UNCHANGED vars)
Spec == Init /\ [][Next]_vars /\ WF_vars(Progress)
Ends == <>(Len(box) > 1)
====

---- MODULE T ----
EXTENDS Integers
VARIABLES n, f
Init == n = 0 /\ f = <<>>
\* Here 7 is first made with <<>>, so the step from it fails
Next == \/ n = 0 /\ n' \in 1..6 /\ f' = IF n' % 2 = 1 THEN <<>> ELSE [i \in {} |-> 0]
        \/ n \in 1..6 /\ n' = 7 + (n - 1) \div 2 /\ f' = f
        \/ n \in 7..9 /\ n' = 10 + n /\ f' = [f EXCEPT !["a"] = 1]
====

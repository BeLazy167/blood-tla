---- MODULE T ----
EXTENDS Integers
VARIABLES n, f
Init == n = 0 /\ f = <<>>
\* A state of level 2 is first made with <<>> or with the function, and stays what it was then
Next == \/ n = 0 /\ n' \in 1..6 /\ f' = IF n' % 2 = 0 THEN <<>> ELSE [i \in {} |-> 0]
        \/ n \in 1..6 /\ n' = 7 + (n - 1) \div 2 /\ f' = f
        \/ n \in 7..9 /\ n' = 10 + n /\ f' = [f EXCEPT !["a"] = 1]
====

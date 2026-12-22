---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES f, n
Init == f = ("k" :> 0) /\ n = 0
Next == \/ n = 0 /\ n' = 1 /\ \E c \in {"b", "a"} : f' = ((c \o "1") :> 1) @@ f
        \/ n = 1 /\ n' = 2 /\ f' = (("a" \o "1") :> 2) @@ (("b" \o "12") :> 3)
\* The invariant meets b12 and a12, each right after its state was made
Inv == Cardinality(DOMAIN ([x \in {y \o "2" : y \in DOMAIN f} |-> 1] @@ f)) < 9 /\ n # 2
====

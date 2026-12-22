---- MODULE T ----
\* A record of W that n has overtaken is not in the filter any more.
EXTENDS Integers
VARIABLES W, n, hit
Init == W = {} /\ n = 0 /\ hit = FALSE
Next == /\ n < 6 /\ n' = n + 1
        /\ \E a, b, c \in 0..9 : /\ a = n /\ c = 9 - n /\ b \in {1, 2}
                               /\ W' = W \cup {[a |-> a, b |-> b, c |-> c, d |-> {a, b}]}
        /\ hit' = (hit \/ \E a, b \in 0..9 : [a |-> a, b |-> b, c |-> 9 - a, d |-> {a, b}] \in {r \in W : r.b > n})
Inv == ~hit \/ n > 0
====

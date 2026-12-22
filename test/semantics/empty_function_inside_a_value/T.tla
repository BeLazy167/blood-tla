---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES n, r
E == [i \in {} |-> 0]
Init == n = 0 /\ r = [a |-> <<E, <<>>>>, b |-> {}]
Next == n < 9 /\ n' = n + 1 /\ r' = IF n % 3 = 2 THEN [r EXCEPT !.a[1] = [@ EXCEPT !["x"] = n]] ELSE r
Inv == n # 7 \/ PrintT(r)
====

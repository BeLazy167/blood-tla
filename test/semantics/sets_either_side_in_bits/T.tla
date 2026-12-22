---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES s, t, x
Init == s = {} /\ t = {<<0, 300>>} /\ x = 0
One(k) == [a |-> k % 8, b |-> <<(x * 3) % 8, x % 7>>]
Next == /\ x' = (x + 1) % 9
        /\ t' = {<<x, 300 - x>>}
        /\ s' = IF x % 3 = 0 THEN {One(x)} ELSE IF x % 3 = 1 THEN s ELSE s \cup {One(x + 1)}
Inv == (IF x > 4 THEN {y \in 0..5 : y < x} ELSE {x * 100, x + 7}) # {2, 200} /\ Cardinality(IF x % 2 = 0 THEN {y \in 0..3 : y # x} ELSE {x * 50}) < 5
====

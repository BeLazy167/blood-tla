---- MODULE T ----
\* TLC evaluates the steps of a trace again, in another way when the specification has printed something.
EXTENDS Naturals, TLC
VARIABLE x
S == {s \in SUBSET {1} : PrintT(<<"constant", s>>)}
Init == x = 0
Next == x' = IF x = 7 THEN CHOOSE n \in {1} : S # {} ELSE x + 1
Inv == x < 3
====

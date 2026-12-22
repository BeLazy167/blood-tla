---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = <<1, 2>> /\ n = 0
Next == n' = n + 1 /\ q' = IF n = 2 THEN Append(q, "a") ELSE SelectSeq(q, LAMBDA x : x < 9)
====

---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q, y
Init == q = <<>> /\ y = 1
Next == y < 5 /\ y' = y + 1 /\ q' \in UNION {[1..2 -> {y, 1}], [1..1 -> 1..6]}
Inv == y = 4 => Len(q) # 2 /\ q # <<3>>
====

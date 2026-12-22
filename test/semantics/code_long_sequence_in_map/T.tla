---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES h, y
Init == h \in {<<1, 2, 3, 4, 5, 6, 7, 8, 9>>, <<{1}>>} /\ y = 0
Next == h' = h /\ y' = y + 1
\* The code asks for more than eight numbers. For fewer the first side is TRUE, but the evaluator reads y as well
Inv == (9 \notin {i + 0 : i \in 1..Len(h)}) \/ y < 2
====

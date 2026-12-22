---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES h, y
Init == h \in {<<1, 2, 3, 4, 5, 6, 7, 8, 9>>, <<{1}>>} /\ y = 0
Next == h' = h /\ y' = y + 1
Low(i) == i < 9 \/ y < 2
\* The code asks for more than eight numbers, and only through Good does the evaluator read y
All(S, Good(_)) == \A i \in S : Good(i)
Inv == All({i + 0 : i \in 1..Len(h)}, Low)
====

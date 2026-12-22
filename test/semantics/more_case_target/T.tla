---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == x'
Init == x = 1
Next == CASE x = 1 -> P = 2 [] x = 2 -> P \in {3} [] OTHER -> FALSE
Inv == x # 3
====

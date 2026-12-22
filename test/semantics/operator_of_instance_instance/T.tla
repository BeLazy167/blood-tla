---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
J(k) == INSTANCE Part WITH c <- k
K == INSTANCE Part WITH c <- 0
M == INSTANCE Mid
Ap(O(_)) == O(1) = 1
Ap2(O(_), a) == O(a) = a
Ap3(a, O(_)) == O(a) = a
Init == x = 0
Next == UNCHANGED x
Inv == LET L == INSTANCE Take WITH O <- J(0)!PO IN L!R
====

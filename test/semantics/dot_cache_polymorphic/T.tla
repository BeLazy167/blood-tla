---- MODULE T ----
EXTENDS Integers
VARIABLE x
ZFirst == [z |-> 0]
GetA(r) == r.a
BigRec == [
    f01 |-> 1, f02 |-> 2, f03 |-> 3, f04 |-> 4, f05 |-> 5,
    f06 |-> 6, f07 |-> 7, f08 |-> 8, f09 |-> 9, f10 |-> 10,
    f11 |-> 11, f12 |-> 12, f13 |-> 13, f14 |-> 14, f15 |-> 15,
    f16 |-> 16, f17 |-> 17, f18 |-> 18, f19 |-> 19, f20 |-> 20
]
Init == x = 0
Next == x < 3 /\ x' = x + 1
Inv ==
    /\ GetA([z |-> 0, a |-> 2]) = 2
    /\ GetA([a |-> 1, b |-> 2]) = 1
    /\ GetA([c |-> 3, d |-> 4, a |-> 3]) = 3
    /\ BigRec.f01 + BigRec.f10 + BigRec.f20 = 31
====

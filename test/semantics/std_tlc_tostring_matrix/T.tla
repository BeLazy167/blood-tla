---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<
    ToString(1),
    ToString(-5),
    ToString(TRUE),
    ToString("hi"),
    ToString("a\nb"),
    ToString({}),
    ToString({1, 2}),
    ToString(<<>>),
    ToString(<<1, 2>>),
    ToString([a |-> 1, b |-> 2]),
    ToString(1..3),
    ToString(3..1),
    ToString(2 :> "a"),
    ToString((2 :> "a") @@ (3 :> "b")),
    ToString([i \in {1, 2} |-> i]),
    ToString("a b" :> 1),
    ToString("1a" :> 1),
    ToString("IF" :> 1),
    ToString("_a" :> 1),
    ToString(Nat),
    ToString(Int),
    ToString(STRING),
    ToString(SUBSET {1}),
    ToString(Seq(Nat)),
    ToString([a : {1}])
>>)
====

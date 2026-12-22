---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x \in 0..2 /\ y = <<>>
Next == \/ x < 300 /\ (IF x % 7 = 0 THEN PrintT(<<"step", x>>) ELSE TRUE) /\ x' = x + 60 /\ y' = y
        \/ x > 200 /\ Len(y) < 3 /\ y' = Append(y, x) /\ x' = x
        \/ x > 290 /\ Len(y) = 3 /\ y' = "done" /\ x' = 0 - 1
C == x % 11 # 0 \/ PrintT(<<"constraint", x>>)
Inv == x % 5 # 0 \/ PrintT(<<"invariant", x, y>>)
====

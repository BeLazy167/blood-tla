---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = <<1, 1>>
Next == r' = IF r[2] = 1 THEN <<{1}, 2>> ELSE <<1, 1>>
Spec == Init /\ [][Next]_r /\ WF_r(Next)
Prop == []<>(r[2] = 1)
====

---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
D == x # 0 /\ <>(x = 0)
E == 1 \div x = 1
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == [](~(~D /\ ((1 \div x = 1 /\ D) \/ <>(x = 9))))
====

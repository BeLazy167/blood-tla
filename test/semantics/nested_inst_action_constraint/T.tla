---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (x % 3)
Init == x = 0
Next == x' \in 0..2
ActC == I!ActOk /\ x' # 2
====

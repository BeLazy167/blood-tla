---- MODULE T ----
VARIABLE x
  THEOREM Thm == TRUE
    Init == x = 0
Next == UNCHANGED x
Inv == x = 0
====

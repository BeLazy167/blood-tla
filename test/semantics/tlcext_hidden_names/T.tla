---- MODULE T ----
EXTENDS Integers, TLC, TLCExt
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Trace = <<>>
====

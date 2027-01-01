# The machine-code engine

This is how blood-tla turns a resolved spec into x86-64 code inside its own process. "Measured" means that a hand-written program was timed before the compiler existed. "The evaluator" is the search without generated code, which `-engine=off` selects.

## 1. The design in one page

```text
resolved spec -> shape of each variable -> operations -> machine code
search:  expand 64 states into a buffer -> look the buffer up -> next 64
                    |                             |
                    +-------- exits --------------+--> the evaluator takes that one state
```

- **Generated code never reports anything.** When it cannot finish, it leaves, and the evaluator takes over one state. The evaluator reports the error in TLC's words, or finds none, and the search goes on.
- **An exit that was not needed costs time. A missing exit is a wrong answer.** Every rule below follows from this.
- **One successor path.** Every state goes through the same buffer and the same lookup, in TLC's order, also a state that the evaluator made.
- A **source** is a state being expanded. An **entry** is one successor in the buffer. A part is **closed** when it reads no variable and all its bound names are known.

What stage 2 leaves out:

| Left out | What happens instead | Comes in |
|---|---|---|
| Values that are of one kind at one time and of another kind at another | `HELD` | not planned |
| Dropping an invariant that follows from the shapes | It is tested. With this and the stored parents, Philosophers7 took 2,179 ms, against 2,133 ms without them in an earlier session. | stage 5 |
| `PEXT` and `PDEP` between two lists | A table from one list to the other, or one test for each member | stage 5 |
| Branches that join after writing different variables | The rest is compiled once for each branch. Past the size limit the action goes to the evaluator. | stage 5 |
| A temporal property together with a VIEW or SYMMETRY | The old search does it, see the end of section 15 | later |

## 2. Shapes

A shape says how a value is written in bits.

```text
Shape = ONE   list            position in a sorted list of known values
      | NUM   low high        value - low
      | BITS  list            one bit for each member of the list
      | FCN   domain part[]   a part for each argument; records and tuples too
      | SEQ   cap part        length, then cap elements
      | SMALL cap part        length, then elements in TLC's order, no repeats
      | HELD                  32 bits: any value
```

`NUM`, `ONE`, `BITS` and `HELD` are leaves, and so are the length and each element of `SEQ` and `SMALL`. A `SEQ` that fits in 64 bits is one leaf. `BITS` with more than 64 members is one leaf for each 64. No leaf crosses a word. A state has at least one word, also when nothing in it can change.

### One representation

**Equal values always have equal bits, however they were made.** Unused bits, unused elements and the padding of a state are zero. A function over 1..n and a tuple are the same value in TLA+, so they have one shape: `FCN` when the length never changes, `SEQ` when it does. Joining the two gives `SEQ` (`one_value_two_ways`).

| Shape | In a state | In a register |
|---|---|---|
| `NUM` | value - low | the number itself, signed, 64 bits |
| `ONE` | position in the variable's list | position in a list that the compiler knows. Two values meet only after one list is mapped to the other. |
| `BOOLEAN` | `ONE` of {FALSE, TRUE} | 0 or 1 |
| `BITS` | the bits | the bits, one register for each leaf |
| `FCN` | its parts | no register: the compiler holds one value for each part |
| `SEQ`, `SMALL` | length and elements | the same bits, one register for each leaf |
| `HELD` | the 32 bits below | the same bits, or a value word of `value.blood` for what was read from a row |

- **Numbers.** The result of every `+`, `-`, `*`, `^`, `\div` and unary minus is compared with the 32-bit range, unless the ranges of its operands prove it. The test stands at the operation, also inside a guard (`guard_overflows`).
- **Writes.** A value is tested against its field when the successor is complete, after every guard. So a value that would not fit in a step that is not taken asks for nothing. Then it is masked to its field.

**`HELD`** has the kind in bits 0 to 2 and 29 bits of payload.

| Kind | Payload |
|---|---|
| 0 number | the number, when -2^28 <= n < 2^28 |
| 1 boolean | 0 or 1 |
| 2 string, 3 model value | the number of its name |
| 4 set, 5 function, 6 tuple | the position of its row in the value store |
| 7 other number | the position of the row of `<<n>>` |

`HELD` refuses a value that cannot be enumerated, such as `Nat`. The evaluator reports that before it encodes, as it does now. The value is made plain first, so equal values have one row and equal bits. A payload that does not fit ends the run with "out of memory". That is a store of 4 GB. `Len`, `Head`, an index and a field of a `HELD` value are read inline from its row.

**An empty function made by `[x \in {} |-> e]` equals `<<>>` and has its bits, but `EXCEPT` treats the two differently:** with an argument that is no number it leaves the first as it is and refuses the second. The error for `f[x]` has other words for each as well. These are the only differences, and hardly any spec comes to them, but a spec with bags or a growing map has such a function in most of its states. So the search begins as if the two were one (`eval.ALIKE`). When the evaluator meets an `EXCEPT` of that kind on `<<>>`, or an application of it that ends the run (`init_empty_function_applied`), it cannot know which one TLC has. It then leaves the whole search, through every run that is open, and the search starts again and keeps the two apart (`grow_either_empty`, `grow_prints_before_it_starts_again`). Generated code asks at such an `EXCEPT`, so the evaluator always comes to it. The trace works out nothing new, except for an `ALIAS` and the second run of the last step after an error in an invariant, which shows no value: when that has an `EXCEPT` and a state of the trace has an empty value, the search starts again before the trace is written (`grow_empty_in_alias`).

The rest of this part is about the second search. The evaluator needs to know which one a state holds. `drive.blood` keeps the row of such a state beside its words (`KEPT`), and the evaluator and the trace start from that row. Generated code sees only the bits, so two rules keep it right (`empty_function_kept_in_every_state`):

- **The driver never gives it a source with a kept row.** The chunk ends before such a source, and the evaluator expands it. So a compiled `x' = x`, and any other value read from the source, holds no such function.
- **A compiled `Init` or action asks where it would write one.** It can only come from an operator that makes a function in this step: `[x \in S |-> e]`, `EXCEPT` on such a value, `@@`, `:>`, `SetToBag` and the other operators of `Bags`, and a choice from `[S -> T]`, each with an empty domain. A closed value `v` shows it at once: `value.plain(v)` and `value.shaped(v)` differ. An empty domain that the shapes rule out needs no test. Otherwise the code tests the number of arguments and asks at 0. A helper returns a value word, and one with the lazy bit is not plain: the code asks. `<<>>`, `Tail`, `SubSeq` and `\o` make sequences and need no test.

A test of an invariant or a constraint needs no rule. The two forms only differ where `<<>>` makes the evaluator fail, and there the code asks anyway.

### Which lists are allowed

`ONE` and `BITS` are for members that TLC can compare with each other. Otherwise the variable is `HELD`, and TLC's error comes from the evaluator (`mixed_union_error`). The test looks at kinds only:

- number with number, string with string, boolean with boolean;
- a model value without a type with anything, one with a type only with its own type or an untyped one;
- two sets when all their members can be compared;
- two functions when their arguments can be compared and, for equal domains, their values too. So records with different fields can stand in one list.

A list has at most 256 members.

- **A set** is `BITS` when its members stand in a list. A set of sets does too, when it has at most 64 possible members, such as the quorums of a small model. Otherwise it is `SMALL`, when a member fits in 64 bits.
- **A sequence** is `SEQ` when an element fits in 64 bits.
- **`SEQ` and `SMALL` take at most 256 bits.** A wider one is given up, because `HELD` takes 32. So is one whose elements would be `HELD`.
- **A variable or a part that never changes** is `ONE` of one value and takes no bits.

### How shapes are found

`infer.blood` runs `Init` and `Next` on **descriptions** of values until nothing changes: one known value, a list, a range, a set, a function with a description for each argument, a sequence, or anything. At the end each description becomes a shape. `-shapes print` shows them, with the reason for each `HELD`.

**A mistake in a description costs a restart, never an answer,** because the write check finds every value that does not fit. That alone is not enough. The analysis also calls the evaluator before the run does, and whatever the evaluator keeps would change the run. So the second half of the guarantee is that **nothing worked out ahead stays**, whether it was given up or not:

| What could stay | What takes it away |
|---|---|
| output, and the names that were met for the first time | `mem.out_cut`, `lex.forget_ranks` |
| kept values: of a definition, a binding, a function or filter that stays lazy, a listed set | all of them pass `value.keep`, which notes the old content while a run may be left. `value.undo` puts it back |
| flags, such as which expression was looked into last and whether the spec has printed | `eval.save_place` and `back_to_place`, which hold all of them |
| the stacks, the state looked at, limits, error handling | `link.restore` and `end` |
| rows in the value store | they stay. Nobody can tell an old row from a new one: orders come from values, never from places |

`link.save` and `link.restore` do this for every run that may be left, also for a helper of generated code. Before, a filter that prints lost its output when a helper listed it first and then gave up. Whoever adds a flag or a cache to the evaluator has to add it there. `test/engine.py` compares runs with and without working ahead on specs whose constants print, fail or meet new strings (`ahead`).

- **Assignments** join into the variable. Numbers, sets, functions and sequences join part by part. Values with nothing in common stand in one list. A set keeps the list of its members as whole values, because that is what `BITS` needs.
- **Guards** make a description narrower for the rest of the conjunction: `=`, `#`, `<`, `\in`, `\subseteq`, also through a field, an index, `Len`, `Cardinality`, a name or an operator. A guard that nothing can pass ends its path. So a label that no step reaches is in no list, and `Len(q) < 3 /\ q' = Append(q, x)` gives 3 elements.
- **An empty function** is taken in as `<<>>`, its plain form, because a shape gives both the same bits.
- **A mixed list** gives an operator the members that it can take. The others are an error, so no step goes on with them.

**Closed parts** go to the evaluator through `link.closed`, under a generated function that can be left. A part gives no value when it fails, prints, changes from one time to the next, meets a new string, or uses up more than 20,000 names and stored words. Then the message, the output and the string are forgotten, and the part becomes an ask at its place. The code asks if it ever gets there (`unreached_error`).

**Limits.** Every state that the search goes on from satisfies the invariants and the constraints. So what they say about a variable cuts what is joined into it:

| What cuts | What happens to the rest |
|---|---|
| `x \in S`, `x \subseteq S` in an invariant, which say the type | dropped. Such a value ends the run, after a restart |
| any other claim in an invariant, such as `x # 4` or `Len(q) < 3` | gets room when that costs no word. Breaking a claim is what a run is there to find, and it should not start again only to report it |
| a constraint | always gets room, because a state just outside is made and written too. It is not expanded, so it leads no further |

**Ranges without an end.** A range that grows for more than 6 rounds, or a length for more than 3, takes its limit or becomes endless. Then up to three more passes go over all of `Next` from what was found and keep only what a step can still make of it. That brings `x' = (x + 1) % 8` back to 0..7.

**What is still endless is a guess:** 8 bits for a number, or 32 when a number of more than 8 bits is in an initial state or written in the spec, 4 elements for a `SEQ`, and for a `SMALL` the larger of 4 and its first size. A length gets twice as much when that costs no word.

**How it stays fast:**

- `Next` is taken apart into cases, one for each `\/` and for each member of a closed set, at most 64 for one action. A case is walked again only when a variable that it read has changed.
- Inside a case only the outermost `\E` is taken apart, up to 8 members. Taking inner ones apart too made no shape narrower in the 25 models, and made NanoMedium 2.4 times slower. Not taking any apart costs Sailfish four words.
- Equal descriptions are one node, so comparing them is comparing addresses.
- What a call gives is remembered with its arguments and the variables it read. An operator that uses itself is walked with all the arguments that its calls pass, until its result no longer grows. After 20 rounds it gives anything.
- A condition may look at 150 parts, an invariant at 10,000, and `\A` at 64 combinations of its bounds. They only make things narrower, so what takes longer is not worth it.

**One budget ends everything.** The analysis has 2.5 million units of work, one for each word of memory and more for what takes longer. Specs made to use all of it took 5 to 11 ms. The most that any of 749 configs of the examples and of tla-ts uses is 0.94 million. When it is used up, the variables that are not settled become `HELD`: those that a case which is out of date can change, and those that such a case hands on to. Before every case was followed once, that is all of them. At the end the analysis gives its memory back.

**What was tried and left out.** Each part was switched off by itself. It went when no spec of the examples repository lost a bit, and none of the 749 configs got more words, more `HELD` or more restarts. Looking into `\A` in an action, following a prime or a call to make a variable narrower, the operators of Bags, members of an unlisted set, and grouping large functions by their first argument were no use to any of them, or two to 27 bits in a test fixture.

### When a shape is too small: restart

The write check asks. The evaluator makes the successors, one does not fit, and the search starts again from `Init` with a wider shape.

- **Where it did not fit:** `encode` returns the node that refused, and `refused_value()` is what that node was given. It can be a leaf, or a function whose domain is another one (`record_changes_fields`).
- **What widens:** `widen(root, node, value)` takes the value in at every node of the same form, so all arguments learn at once. A number goes to 8 bits, then to 32. A `SEQ` or `SMALL` goes to twice its cap, then to `HELD`, and to `HELD` at once when that takes more than 256 bits. A list takes in the new members, then becomes `HELD`. Another kind of value or another domain goes to `HELD` at once. So each form in a variable restarts the search at most twice. A 32-bit number cannot fail, because the arithmetic check comes first.
- **What is reset:** the shapes, the code, the states, parents, table, buffer, cursor, all counts, the level, scratch memory, and the registers of `TLCSet`, which go back to their values after the ASSUMEs.
- **What stays:** the parsed spec, constants, ASSUME results and the value store. A value keeps its row. What the first try kept of constants, its flags and the names it met go back to what they were (`link.mark`, `link.back_to_mark`). Otherwise a constant that prints when it is first listed would not print again, and the output would no longer match (`ahead_and_again`).
- **Output:** the search is deterministic, so the new run writes the same bytes first. The driver keeps `mem.place()` from the start of the search and calls `mem.again` with it at a restart. What was written since then is dropped until something new comes. So nothing is printed twice and nothing is lost.
- A spec that uses `RandomElement`, `JavaTime`, or `TLCGet` with a string has no such guarantee. All its variables are `HELD` from the start, and nothing restarts.

## 3. Operations

An operation is four words `[what, a, b, c]`. Its number names its result, a 64-bit value that never changes. Only a `CELL` changes.

```text
values    CONST LD LD4 AT BASE  ADD SUB MUL AND OR XOR ANDN SHL SHR
          LOW REST COUNT  PICK TEST
effects   ST PUT PUT4  CELL SET  BR LABEL JUMP  FETCH BUMP  ARG CALL SLOW  LEAVE
```

`PICK` chooses without a branch, and its constants have 64 bits. `SLOW` is a call on a rare path that saves every register itself. Operations on constants are worked out at once, and a branch on constants becomes a jump or nothing.

`tape.blood` keeps these rules by itself, so its callers bracket nothing. The probes broke each of them once:

1. After a label, nothing made since the first jump to it is shared. The jump may have skipped it.
2. An operand that a jump may have skipped stops the compiler with a message.
3. After `CALL` or `SLOW`, nothing loaded from the context block is shared. Blood may have moved it.
4. At the head of a loop with a call or a `BUMP` in it, the same holds, because of the second round. The caller says so by placing that head with `loop_here`, and any other label with `here`. It is the one thing the list cannot see by itself.
5. What is made from a cell is not shared, and a cell plus 0 is not the cell.

`load` is for words that this code does not write itself. Those are read with `emit(LD, ...)`.

## 4. From an action to successors

The compiler walks the action as `eval.step` does, with a continuation for the rest of the conjunction. The successor being made exists only in the compiler: for each word, the bits replaced, the known part and the computed part. Going back to an earlier choice costs nothing at run time.

| TLA+ | Operations |
|---|---|
| `A \/ B` | A with the continuation, a label, B with the continuation |
| `\E x \in S : A`, `S` closed | A once for each element, in TLC's order, with `x` known |
| the same, `S` a `BITS` value | one copy for each member behind a bit test, or a loop over the bits |
| `\E x \in S : A`, where the copies pass 3,000 operations | one copy in a loop over the bits, with `x` a position in the list |
| `\E x \in S : A`, `S` a set of members that are worked out | the members go to memory, and a loop takes the lowest one that is higher than the last. So they come in TLC's order, and equal ones once |
| `\E x \in S : p` in an action, where `p` gives no variable a value | the number of members that pass, and one copy of the rest that runs as often. TLC makes a successor for each witness |
| `\A x \in S : A` in an action, `S` a `BITS` value | for each member two ways to go on: it is there and `A` holds for it, or it is not there |
| `x' = e` when `x'` has a value | a comparison |
| a record built from small fields | a table, copied out of the value store, because rows move |

Copies are the default, because a known member makes the shortest code. An action that passes 120,000 operations, or has more than 400,000 expressions to look at, is written once more. Then a set gets a loop after 375 operations instead of 3,000, and an operator that uses itself asks at once. If that is too long as well, it asks. `IF` and `CASE` are tried in up to three ways, so nested ones reach the second limit first (MCbtree).

**When that is too large as well, definitions that search for their value are remembered** (`SHARING`). Such a definition has a `CHOOSE`, a filter or a set made from another in it, and it is written out at each use otherwise. EWD998PCal checks that it refines a spec whose `token` is found by two `CHOOSE`s over bags: written out, its step property takes more than 120,000 operations, and with `token` from a table 89,737. A tuple or a record is still put together from its parts, because all of it is another value in nearly every state. An action that only takes too long to look at skips the try with loops. The specs are `property_of_search*`.

### How the compiler sees a value

`code.blood` walks an expression with a **description** in place of each value: which values are possible, and the operations that give the one that is there.

| Description | Holds |
|---|---|
| `KNOWN` | a value |
| `NUM` | a number and the range it is in |
| `BOOL` | an operation that is 0 or not |
| `ONE` | a position in a list |
| `BITS` | one bit for each member of a list |
| `FCN` | a description for each argument |
| `PART` | a part of a state that has not been read yet |
| `RANGE` | the two ends of `a..b` |
| `POWERS` | all subsets of a set. `\in` looks at that set only. As a bound it is listed, for up to 8 possible members |
| `FEW` | at most 32 members that are each worked out, see "Sets that are worked out" |
| `RAW` | a `SEQ`, `SMALL` or `HELD` value: its leaves. `seqs.blood` works on the first and the last. A `SMALL` one is read as `FEW` |

- **A closed part is a value.** `link.closed` works it out. One that gives none is an ask at its place.
- **What can ask is written twice.** `mark` and `undo` take operations back. A condition or an `IF` is first written without branches. When something in it can ask, that is taken back and written with branches, so TLC's order holds.
- **An operator on numbers with few values is a table** of all its results: `%`, `\div` and `^` where the second operand is not known. Pairs that TLC refuses ask.
- **A part whose names have few values together, 256 at most, is a table too.** This is for a function that uses itself, such as the maximum of a small set. The evaluator works it out for each value. Where that fails, the code asks.
- **A name keeps its description** as long as every way to the present place has worked it out, and never when it reads the successor.
- **An argument outside the domain of `EXCEPT`** leaves the function as it is in TLC. The code asks there unless the argument is known.

### Sets that are worked out

`sets.blood` compiles them. There are two forms.

**`BITS`: one bit for each possible member.** A filter, `\A`, `\E`, `CHOOSE` and `Cardinality` of a filter all ask one question: which members pass? The members with one condition stand together, so the answer takes one mask and one `PICK` for each condition. A closed condition is a mask alone. A map moves bits that go equally far together.

**`FEW`: a row of slots**, for a set of sets or of numbers that are far apart. A slot has:

- an operation that is 1 when the member is there, and the description of the member. What the description says of a member that is not there means nothing;
- a **run**. The members of one run stand in TLC's order and differ from each other. So a filter or a difference keeps the order, and a union has the runs of both sides;
- maybe a shorter test, for where an unused element has no bits that matter.

To write a `FEW` into its `SMALL` shape, the code counts for each member how many come before it, drops repeats, and asks when there are too many. A single new member among members in order is compared only up to its place. TLC's order of two sets is: fewer members first, then the set that has the lowest member that only one of them has.

**The rules that keep it right:**

- A set is worked out in full by TLC, and all that can happen on the way is an error. Every error is the same ask, so the order inside does not matter. But a member that is not there must never be the reason of an ask. So **what can ask for a member stands behind a test that it is there** (`sets_filter_absent`).
- A quantifier stops at the first member that decides. Members of two runs may stand in another order than TLC's. So when the condition can ask as well, the code asks (`sets_row_error_order`). That includes the members behind one that decides for certain, which need no code of their own: the compiler looks at them only to see whether they can ask (`sets_some_before_error`, `sets_member_before_error`).
- TLC compares the members when it makes a set. Two members whose kinds cannot be compared ask, also when nobody looks at them. A set without members is still a set: it cannot be compared with a number (`sets_row_none_and_number`).
- An unused element has bits that are all 0, and some member may have those bits too. The test whether it is used is left out only for a value with other bits (`sets_row_first_of_list`).
- What takes more than 16 operations for a member is done only when the member is there.

### Initial states

`Init` is compiled in the same way, up to 5,000 expressions, because it runs once and code for many states costs more than it saves. A set of more than 64 records, functions, tuples or numbers in `x \in S` becomes loops, one for each part of the value and the last part innermost, which is TLC's order. The same holds for a filter over such a set, when nothing in its condition can ask: the evaluator tests all members before it makes the first state. Names without a prime are then those of the state being made. Every test applies to an initial state, also one that reads nothing, because there is no source that passed it. A function that is applied as an action asks: TLC works out all of it there.

### The order in which TLC goes through a set

`CHOOSE`, a quantifier, a map and a filter put a set in order first. **Only `x \in S` that gives a variable its value, in `Init` and in `Next`, goes through `S` as it is.** The evaluator (`in_turn` in `eval.blood`) and the compiler (`values_in_turn` in `code.blood`) do the same:

- A `UNION` that is not written out goes through its sets in their order, and through each of them in its own order. `A \cup B` goes through `A` and then through `B`. A member of two sets comes twice, and each time counts as a state that was generated.
- TLC writes a `UNION` out, sorted and each member once, only when every set in it is written out. `a..b` and `SUBSET S` are not, so `UNION {4..6, 1..2}` is gone through set by set.
- `\cap` and `\` follow the set that they take the members from, a filter follows its set, and functions, records and tuples follow their parts, the last one fastest.

The compiler asks when such a set depends on the state, and it writes out at most 256 members. One difference is left: TLC keeps a named set in order after something has asked for its size or compared it, and here that has no effect (`test/engine/apart/order_named_after_size`).

### `@` in an operator

TLC works out the body of an operator with arguments among the names of its caller. So `@` there is that of the innermost `EXCEPT` around the call, also for an operator of a `LET`, for one that was passed on, and for one that `SelectSeq`, `SortSeq` or `BagOfAll` applies. A `LET` definition without arguments keeps the `@` of the place where it stands. `with_at` in `eval.blood`, `infer.blood` and `code.blood` is this rule.

TLC also reads the parameter of a `LAMBDA` by its name in the caller, so under recursion it can be that of another call. That is an error of TLC and is not copied (`test/engine/apart/lambda_own_parameter`).

### Sequences

`seqs.blood` compiles `Len`, `Head`, `Tail`, `Append`, `\o`, `SubSeq`, an index, `EXCEPT`, `=`, `DOMAIN` and membership. A sequence of a known length is an `FCN` on 1..n, so its elements are described one by one. For the others:

- **Two forms at once.** A `SEQ` value has its leaves, and beside them its length and its elements apart. Elements that take at most 63 bits together stand in one word. `Append` is then a shift and an OR, and `Tail` a shift. What nobody uses is never written, so the second form costs nothing.
- **Bits behind the length are 0** after every operation. So two sequences are equal when their lengths and their words are.
- **A longer sequence has room until it is written.** `Append` to a sequence of at most 3 gives one of at most 4. The write asks when there are 4.
- **Elements of another list.** An element gets the bits of the sequence that it goes into. When it has none there, the code asks. When it can never have any, both get a list that holds all of them.
- **An index that `EXCEPT` does not find changes nothing.** The new element is worked out in any case, from the first element, so there is no branch.
- **What a test has shown** is noted (`code.note`, `code.shown`), so `Head(q)` behind `q # <<>>` does not test it again. A note holds as long as every way to the present place has passed its test.
- **Strings.** `\o`, `Tail` and `SubSeq` of a string are worked out for each value that the string can have. One that would be new asks.

### Held values

`Len`, `Head`, an index, a field and `Cardinality` are read from the row. The kind is tested first and nothing is read before that test. Rows only move while Blood runs, so what was loaded before a call is found again.

What makes a new value, compares two values or looks for one in a set is a function of `seqs.blood`. **Its result is remembered by its two operands**, in a table for each operation. The code looks there first and calls only when the result is not there. This is right because rows never change or move to another place in the store, and equal values have one row. In MCLamportMutex 166 calls serve 2.7 million successors.

- The call is a `SLOW`, so all registers stay as they are where the result is found.
- In a step a function that fails leaves. **In a test of an invariant it cannot**, because the cursor of the lookup is in registers. There it runs inside a run of its own, and when it fails the result is "undecided": the code asks, and nothing is remembered. So the lookup does not need `HELPERS`.
- A number or a place that does not fit in 29 bits asks where it would be written.
- `1..Len(s)` of a held `s` has no known end. The code goes through the first eight numbers and asks when there are more.

### What the evaluator works out once

Some expressions have no operations: `@@` and `:>`, a function whose domain changes, `SelectSeq`, the operators of Bags, a filter over a stored set, a `CHOOSE` over one. **The evaluator works out the value, and a table remembers it by the bits of everything that the expression reads.** `recall.blood` does that for any expression, `held.blood` for the operators on stored sets, and `tables.blood` has the tables.

- **What it reads** comes from the text: the variables, also through definitions, and the names, by what they are bound to. A name whose value can be worked out without an ask is a part of the key. The evaluator works out any other name itself, and what that one reads is read here. So a name that TLC never needs does no harm (`deep_unused_name`).
- **The key** is the state words with the bits of all other variables cleared, and behind them the values of the names in the bits of their shapes, 16 words at most.
- Code looks in one slot of the table and calls only when another key is there. The table keeps every answer and grows. Copies of one expression that read the same share a table.
- **Two copies share a table only when all that the evaluator is given is the same:** the expression, whether it is a condition, which variables are read whole and which as a part of the key, the shape and the variable of each part, and which binding each name has. One operator in two branches that leave other variables unchanged has other parts in each (`recall_branches_share`).
- A name under a prime, as in `Low(v) == v'`, has the value that its text has in the next state. So what its text reads is part of the key, and not its value now.
- **Nothing is remembered that is not a value:** when the evaluator fails, prints or meets a new string, the step is left as after any failing helper, and in a test the answer is "undecided". An expression with `TLCGet`, `TLCSet`, `RandomElement`, `JavaTime`, `Print` or `ENABLED` is refused at once.
- The compiler turns to this **where it would only ask**, at the innermost expression for which it is possible. `eval_at` and `go_true` do that in one place, so no operator has to know about it. `-stats` counts the calls and names the expressions with the most values.

**A stored set in a quantifier or an `\E` of an action is gone through in its row,** which has the members in TLC's order. The same holds for `DOMAIN f` of a stored function. A range `a..b` with an end that nothing limits is gone through by counting.

**A filter over a stored set is a bit for each member that passes,** as long as the row has at most 64 members. All of them are tested first, as TLC does it, and only then is the result used. `Cardinality`, `\E` and a second filter read the bits, and the set itself is only made when something needs it as a value. A larger set goes to the table above.

**One member is added to a stored set without sorting it again** (`H_ADD`), which is what `msgs \cup {m}` does in most specs with messages.

### Operators that use themselves

There are three ways, in this order:

1. **Written out,** as long as a known argument decides how deep it goes, such as a known set that loses one member in each call. A call with the same known arguments as the call around it would never end, and an ask on any way through it counts as a failure. Then the whole call is taken back.
2. **A function of generated code** (`calls.blood`). Its arguments and its result are the leaves of a description, each in a word of memory, and it returns 1 when it asks. The descriptions are found by writing the function without keeping it: a call inside it adds what it passes, and gives what is known of the result so far. After three rounds a range of numbers that still grows becomes any number, and after six rounds everything else becomes a held value. A counter of the depth asks at 2,000 calls. A function reads variables only from the source or from the entry that is tested. **Its code counts as there only when all of it has been written.** When it grows while it is written, nobody has a call of it yet, and the definition goes to the third way. A form has no operations: whoever opens one, such as the form of a small set, gives it some first (`deep_sum_of_few`). Every function is written as in a test, so one does for the steps and for the invariants. At most 11 lists of operations stand inside each other, and a call that would need one more goes to the third way.
3. **Remembered,** as above: when an argument is an operator, when it reads the next state, or when it sees names from around it.

### What has no operations yet

It goes through one of three hooks in `code.blood`: `SETS` for filters, maps, `CHOOSE`, sets that are built and small sets, `SEQS` for sequences and held values, and `ENABLING` for `ENABLED`, which `code.blood` fills itself (section 14). `QUANTIFIED` gives a quantifier as a value, without a branch. A hook finds the node and its names, or descriptions of the operands, and returns a description. Until a module sets it, it asks, and `-stats` counts the ask under its reason. What a hook was given is put back when a hook inside it is done.

`code.blood` also hands over a `RAW` value wherever it needs something of one: a number or a boolean (`R_NUMBER`, `R_TRUTH`), the form of another description (`R_INTO`), a function on a known domain (`R_SPREAD`), a description that covers two (`R_EITHER`), and `EXCEPT` (`R_EXCEPT`).

What a hook refuses goes to `recall.blood`. What that refuses asks.

### When every variable has its value

**The rest of the conjunction is then one condition with one exit** (`init_predicate_after_assign`, `changed_disjunct_count`). This holds for `Init` and for `Next`. The compiler checks it each time it takes up the next item of the continuation, and it knows the answer, because it follows each path by itself.

A condition follows TLC's rule for values, from left to right: `/\` stops at the first false side, `\/` and `=>` at the first side that decides, `\E` at the first witness. So `(x' = 0 \/ x' = 0) /\ (TRUE \/ TRUE)` makes two successors. The stage 1 evaluator still makes four, so `-compare` cannot judge this rule until that is fixed and `changed_disjunct_count` is in `test/semantics`. `x' = e` and `UNCHANGED x` are comparisons there.

### Order inside a step

**A test may move ahead of another only if the one it passes cannot ask.** The same holds for a write, a `LET` and a helper call.

**Whatever makes `eval.blood` or `value.blood` call `fail` or `failed` can ask.** To compile an operator, read its code in those two modules and test for every such call that the shapes do not rule out. Examples are a modulus below 1 (`negative_modulus`) and `0 ^ 0` (`power_zero_zero`). A closed part that gave no value and every helper can ask too. A value that the evaluator works out is tested even when nobody uses it, such as the other fields of a record from which one is taken (`unused_field_error`).

- **Gathered tests.** Tests "leaf = constant" on one word become one masked compare. Gathering ends at the first operation that can ask, and what is gathered is tested before it (`order_error_first`).
- **Filters.** For each member of the list, the conjuncts of `{m \in S : p(m)}` are walked from left to right with `m` known. A closed false one drops the member, unless an earlier open one can ask. A closed one that fails puts the member in the ask mask. The code asks when `S` has a member of that mask, and then ands `S` with the mask of the rest (`filter_order_error`).
- **Values.** `PICK` is used for `IF` only when neither side can ask. Otherwise the sides stand behind a branch.

### What the compiler may conclude

A review of step 4 found each of these rules broken. The specs beside them hold them now.

- **After an ask that may happen, the code knows less than it seems.** What it concludes holds for the values that do not ask, but where it asks, the evaluator goes on. So a test that can ask counts as one that reads every variable its text names. Otherwise a step skips an invariant that it can break (`code_held_equal_in_invariant`, `code_long_sequence_in_invariant`).
- **There is no description only where the code has asked.** Anywhere else a test on it would pass unseen. So whatever receives none calls `lost()`, which asks, and `-compare` stops there, because it is a mistake of the compiler.
- **A label that something jumps to is placed, also when the code after it asks.** Otherwise the jump goes to code that has nothing to do with it. At the end of each step, test and function the compiler looks for labels that were left open, and `-compare` stops when there is one (`sets_of_sequences_one_more`).
- **A constant set whose text prints or fails stays an expression.** TLC works it out at each use, so `x \in S` is no fact about the shape of x (`sets_constant_filter_prints`).
- **A known value can hold a part that TLC does not list,** such as the `0..1` in `[a |-> 0..1, b |-> 1]`. It is still a function with a value for each argument (`code_lazy_part_in_invariant`, `code_lazy_part_compared`).
- **Whether a value is known is asked after it was opened.** A part of a state without bits turns out to be known only then. A comparison with a closed set is an error for a value of another kind, not FALSE (`code_member_of_other_kind`).
- **A condition that is taken for a value still has to be a boolean,** each side that TLC looks at, also the only one of a list (`code_both_sides_no_boolean`, `code_one_side_no_boolean`).
- **An expression is one condition only if its arguments are.** In `\A i \in S : Op(A \/ B)` the argument can make a state twice (`code_call_with_disjunction`).
- **The compiler's own numbers have 64 bits.** Two ranges of 32 bits have 2^64 pairs, which is 0 (`code_table_of_all_numbers`).
- **A unique-witness `CHOOSE` may evaluate its predicate once per member only when nothing in it can ask and the inner quantifier does not read the outer bound name.** In `CHOOSE x \in S : P(x) /\ \A y \in S : P(y) => y = x` (or `y # x => ~P(y)` or `~P(y) \/ y = x`), when `S` has no duplicate slots, all its members can be compared, and `P` is a boolean that never asks for any member, evaluating `P` once per member and asking unless the count of passing members is 1 matches TLC. Both the inner set and inner predicate must be checked with `x` hidden (`hide_name`) and `y # x`, so a shadowed outer `x` or a reference to the chosen `x` falls back to the full loop (`sets_unique_choose`, `sets_unique_choose_shadow`, `sets_unique_choose_error`).

### Finishing a successor

`done` runs when the continuation is empty. The order is fixed:

1. A variable without a value: ask.
2. Write checks: ask.
3. State constraints. TLC tests them before those on the step (`code_constraints_in_order`, `code_state_constraint_first`).
4. Action constraints, on both states, always. A false one in 3 or 4 sets `OUTSIDE`, and the rest are not tested.
5. Step properties, on every entry, and the properties of the start on initial states. One that is false or cannot be decided sets `STEP`. It does not ask, because the lookup comes first. That only sets a flag, so the code does it before 3.
6. The entry, with the flags of section 6. The slot is prefetched.

A constraint that cannot be decided asks.

### Effects

An operator has an effect when it writes, when it changes from one time to the next, or when it can **meet a new string**. TLC orders strings by when it first meets them, so making one decides a later `CHOOSE` (`new_string_order`). These are `Print`, `PrintT`, `TLCSet`, `TLCGet`, `RandomElement`, `JavaTime`, `ToString`, and `\o`, `SubSeq` and `Tail` when they may get a string. An action or a constraint with an effect goes to the evaluator whole. An invariant with one is never skipped.

`-compare` notices a mistake here. It reads `lex.ranks()` before and after the evaluator repeats a source that generated code did without an ask. A change means that the evaluator met a string there which the code did not. It is an error, and the same holds for an invariant that was skipped.

## 5. The contract

[src/ctx.blood](../src/ctx.blood) has the offsets of the context block, the exit reasons and the flag bits. Steps 1 to 3 share it and these signatures. All numbers are `i64`. A list of words is an address.

```text
entry   [state words W] [top 32 bits of the hash | flags] [key words K]     K is 0 without a VIEW and SYMMETRY
slot    [top 32 bits of the hash | state number + 1]                        0 is empty
        or the state word with bit 63 set, in the second layout             0 is empty
```

```text
tape.setup()  start()                       a new list of operations
tape.int(x)  one(what, a)  two(what, a, b)  test(cond, a, b)  pick(a, b, c)  load(base, at)
tape.field(word, shift, width)  with_field(word, shift, width, v)
tape.emit(what, a, b, c) -> value           as it is: never shared, never worked out
tape.call(target, a, b, c, d, e) -> value   a Blood function; arguments that are not there are 0
tape.label()  here(l)  loop_here(l)  branch(cond, a, b, l)  jump(l)

x64.setup()  assemble() -> code             the function that the list describes
x64.unseal()  rewind()  seal()              write, write again from the start, make executable
x64.move_out(code) -> code                  the newest function to pages that these three do not touch
x64.SPILLS  written()  CHECK_STACK          for -stats, and for tests

link.setup() -> bool                        after x64.setup(); false when the processor cannot run the code
link.run(code, ctx) -> exit reason          runs may nest, also with one context block
link.leave()                                ends the innermost run with ASK; it does not return
link.save(p)  restore(p)                    the evaluator's state around a run that may be left; SAVED bytes
link.closed(node, env) -> value | NONE      a large set stays lazy; closed_within(node, env, most) has a limit, and USED says what it took
link.attempt(f) -> bool                     runs f, which may use closed; false when it failed. Nothing of either stays
link.mark()  back_to_mark()                 before a search, and before it starts again: kept values, flags and names of its start
link.noted() -> notes                       for value.undo(notes), which puts back what was kept since

infer.infer(inits, action, invariants, constraints) -> roots     the shapes, not placed yet; after link.setup()

shape.one(list) number(low, high) subset(list) sequence(longest, element) small(most, member)
shape.function(domain, s) record(domain, parts) held() copy(s)     subset, sequence and small give 0 when it gets too wide
shape.kind(s) a(s) b(s) bits(s) word(s) shift(s) part(s, i) set_part(s, i, x)      reading a shape
shape.leaves(s) leaf_bits(s, i) leaf_word(s, i) leaf_shift(s, i)   where each leaf of BITS, SEQ or SMALL is
shape.show(s)                               the shape in the notation of section 10
shape.all_held(n) -> roots                  one shape for each variable
shape.place(roots, n) -> W                  gives each leaf its word and shift; used() is then the number of bits.
                                            A part without bits gets word 0 and touches no memory
shape.encode(s, value, words) -> 0 | node   words are zero before; refused_value() is what the node was given
shape.decode(s, words) -> value
shape.widen(root, node, value) -> root | 0  0 when the value has no end
shape.comparable(x, y)  joined(list, more, longest)     what can stand in one list

visit.layout(W, bits, K, edges) -> layout   the one place that decides
visit.clear(ctx)  room(ctx, n, grow)        an empty table; space for n more states
visit.grower(layout) -> code                for room
visit.push_entry(words, W, flags)           operations: write an entry at OUT and fetch its slot
visit.finisher(W) -> code                   puts the hash into the entry at NEXT
keys.choose(roots, vars)  settle(W)  keyer() -> code        the shape of a key, and the code that writes them, see section 15
visit.lookup(W, layout, can, checks) -> code        can: DEADLOCK + OUTSIDE + SAME + STEP + HELPERS + EDGES
        checks(entry, last word, label)     operations: test a state, jump to the label when it fails or is undecided
```

```text
drive.SHAPES INITIAL SUCCESSORS CHECKS CAN  what a generator gives the driver; all but CAN are functions without arguments
drive.ASK_LABEL                             where INITIAL and SUCCESSORS jump to when the evaluator has to take over
drive.ENTRY LAST BAD_LABEL                  what CHECKS tests, and where a test that fails or is undecided jumps to
drive.LABELS                                works out the label of every state after the search, see section 14
drive.drain_when_full()                     operations; INITIAL and SUCCESSORS put them after an entry when they can write
                                            more than drive.SPARE bytes
```

`drive.blood` writes the loop over the sources, `AT`, `ENDS` and the drain before each source. `SUCCESSORS` only writes the entries of one source, and `INITIAL` those of all initial states. Without a generator both are one jump to `ASK_LABEL`, every shape is `HELD`, and `CHECKS` sends every new state to the evaluator.

**There is one hash definition**, the operations in `visit.blood`. Blood never computes a hash. For an entry of its own it writes the words and flags and runs `finisher`. `grower` makes the code that moves the slots to a larger table, from the same operations. With state numbers the slot keeps the 32 bits that choose it, with states it is hashed again.

**What is not there yet.** A callee mode of `assemble` has no parameter until it is built. `visit.layout` is also told the number of key words, and `push_entry`, `finisher` and `lookup` go by it.

**Calls.** `r12` is the context block, `rbp` the source, `rbx` the next free entry. Values needed after a call are in `r13` to `r15` or the frame, others in `rdx rsi rdi r8`-`r11`. `rax` and `rcx` serve inside one operation. Without a free register, the value with the fewest uses goes to the frame, where a use in a loop counts 8 times.

- Blood calls generated code through a function value made in memory: the code, then the context block, which arrives in `rdi`.
- Generated code calls the address in a function value. The wrapper there drops `rdi`, so arguments are in `rsi rdx rcx r8 r9`. It is only right for a function of the module that takes its value. Others need a local one around them.
- `rsp` is a multiple of 16 at every call. A debug build tests it.
- An address into the value store, the states or the table never lives across a call. The helpers of `seqs.blood` take and return the 32 bits of a `HELD` value, and give a value word for what they read from a row.
- **A helper that fails** cannot return through Blood. While generated code runs, `value.FAIL_START` is a function that calls `link.leave()`. The driver calls `link.save` before the run. On `ASK` it calls `link.restore` first, which puts back the value stack, scratch memory, `eval`'s call depth, the output position and its holds.
- Before the checks, a lookup with `HELPERS` writes its whole cursor, with `NEXT` behind the entry. `MADE` is worked out from its value when the source began. So nothing is counted twice when the helper succeeds and a later exit writes the cursor again.

**CPU.** The encoder uses BMI1, BMI2 and `POPCNT`. `link.setup` asks the processor for them. Without them the evaluator does the search and says so.

**What step 1 changed elsewhere:** `mem.blood` has `unmap`, `huge`, `runnable`, `place` and `again`. `lex.blood` has `ranks` and `forget_ranks`. `eval.blood` has `depth`, `depth_back` and `closed`, and does not keep a value that met a new string as if it were constant. `value.ROWS` and `value.typed` are public. `build.sh` allows the three new system calls, and `build.sh OUT PROGRAM` builds a test program.

**What step 6 changed elsewhere:** `tape.blood` has `fixed`, a load that is shared because the word never changes, and `undo` may take back a call. `handle` and `from_handle` of `shape.blood` are public. `compare.blood` has the letter `q`.

**What step 2 changed elsewhere:** `value.PATIENCE` ends a closed part that takes too long. It counts each bound name and each stored word, and `value.STACK_END` is lowered with it. `value.keep` notes what it overwrites while `value.NOTES` is set. `eval.save_place` holds every flag. A node of `parse.blood` has two more words, which belong to `infer.blood`. `resolve.part` is public. `mem.blood` has `now` and `ready`. `search.blood` calls `show_shapes` in three places, which do nothing without `-shapes`. Only `link.leave_on_failure` takes the address of `leave`, because Blood wrote its wrapper twice when three places did.

**What stage 3b added:** a second place that generated code calls, itself.

```text
tape.begin_list()  end_list()               a list for a function inside the one that is being written; may_begin_list() has a limit
tape.CODE_CALL                              calls the function whose code address stands in the word at c; returns 1 when it asks
tape.note_usable make_usable skip           what may be used at a second place that only one place leads to
code.begin_other(which)  end_other(place)   the compiler's own state around such a function
code.RECALL  CALLED                         hooks for an expression that would ask, and for an operator that uses itself
code.eval_straight                          tries an expression without a branch, and fails early when it needs one
code.HOPELESS                               how many places ask in every case. A loop where it grows becomes copies

tables.looked_up(table, keys) -> answer     operations: one slot, and a call when another key is there
tables.operation(what, a, b, c)             an operator on stored values by its number, remembered
code.recall(node, env, condition)           the evaluator's value, remembered by all that it reads; recall.blood does it
link.leave_all()                            ends every open run, for a search that has to start again strictly
```

A table keeps each answer for as long as the search runs with these shapes. Its slots may move at each call, so code reads their address each time. A word of the frame is free after the last use of its value, so a generated function gets its arguments and gives its result in memory of its own.

**What stage 3b changed elsewhere:** `eval.blood` has `ALIKE` and `UNSURE`, and `eval.save_place` holds the first. `value.blood` has `has_empty`, keeps no value whose names stand in `PASSING`, and leaves function sets of different sizes in a set as rules, because their sizes already say their order. `search.blood` has `uses_except` and `no_report`. `drive.blood` starts the search again without `ALIKE`. `infer.blood` goes through `\A` in an action.

## 6. The search

A chunk is up to 64 sources of one level. Only what the driver does on each exit is written here. The counts, level lines and traces stay as in `search.blood`.

**Expand** starts at source `AT`. For each source it writes `AT`, makes the entries, and writes their end to `ENDS`. When the buffer reaches `LIMIT`, it drains: before each source, and after each entry where a source can have an unknown number of successors.

**Look up** starts at the cursor: `NEXT`, `SOURCE`, `FRESH` and `MADE`. Sources below `CLOSED` are complete. Entries after theirs, up to `END`, belong to a source that is still open. The first round fetches the stored states that the slots point at. The second works in order:

1. When a source is closed: if deadlock is checked and it made no entry, now or in an earlier run, leave with `DEADLOCK`. Otherwise count its outdegree.
2. An `OUTSIDE` entry goes to step 6, also when it is `SAME`. A step that changes nothing and fails an action constraint is still checked (`unchanged_outside_prints`).
3. A `SAME` entry is finished.
4. With state numbers in the slots, compare the hash bits, then all words of the stored state, or of its key when there are keys. With states in the slots, compare the marked word, and read no stored state. A hash collision cannot hide a state. A known state goes to step 7.
5. A new state gets its words, its parent, which is `FIRST + SOURCE`, and its slot.
   When edges are asked for, the number of the state goes to `EDGES`, for a known state too, and when a source is closed the number of edges so far goes to `EDGE_ENDS`. An entry with `OUTSIDE` or `SAME` has no edge.
6. Test what the flags name. When a test fails or is undecided, or the entry has `STEP`, leave with `CHECK`.
7. A known state with `STEP`: leave with `PROPERTY` (`step_property_known_state`).

| Exit | The driver |
|---|---|
| `DONE` | goes on |
| `DEADLOCK` | reports it for `SOURCE`, and ends |
| `CHECK` | decodes the entry before `NEXT`. The evaluator tests the invariants in the order of the config, then the step properties. It reports and ends, or the lookup runs again. |
| `PROPERTY` | the same with the step properties only |
| `ASK` from expand | takes over the source at `AT`, as below |
| `ASK` from the lookup | a helper failed: puts back the evaluator's state, then the same as `CHECK` |

**Generated states** are the entries up to `NEXT`, so what stands behind a violation is not counted. Everything is taken in the order of the sources and their entries (`deadlock_before_violation`, `violation_before_error`, `error_before_violation`).

### After an ask

1. Look up the entries of the sources before `AT`. A deadlock or violation there ends the run first.
2. Drop the entries of `AT` that are still in the buffer. `MADE` says how many of its successors a drain has already looked up.
3. The evaluator expands `AT` from the start. It skips `MADE / visit.entry_bytes(W)` successors. Each other one is finished alone, before the next one is made. **The driver does in Blood what `done` does in code, in the same order:** state constraints; action constraints on both states, but not for an initial state; step properties. It sets `OUTSIDE` and `STEP` from them and all flags for checks. Then come `encode`, `finisher` and the lookup. If the value does not fit its shape, `eval.stop()` ends the expansion and the search restarts. Step 3's search, where the evaluator makes every successor, uses this same path.
4. An error is reported by the evaluator, at its place in the order.
5. Close `AT` with no entries left, set `AT` to the next source, and expand again.

### Drains

`drain` runs the lookup with `CLOSED` = `AT` and the entries of `AT` as the open source. It handles every exit of that lookup as above and runs it again until `DONE`. Then it empties the buffer and puts `OUT` and `STATE` back, because the states may have moved. It never encodes a value, so it never restarts.

**An expand that is left after a drain must not take back what the drain did.** So `drain` puts `value.FAIL_START` back to the function that reports, and at its end the driver saves the evaluator's state again: the output position, its holds, and the number of strings that have been met.

### Reports

`search.blood` writes every message, count and trace for both searches. Before it does, it calls `BEFORE_REPORT`. The driver then gives it the counts and the states on the way to `SOURCE`, decoded and numbered from 0. So no other state is ever decoded for a report. An initial state from generated code is made again by the evaluator, because TLC shows it as the spec writes it, such as `1..3`.

**Initial states** use the same path. `FIRST` is -1, there is one open source, and its outdegree is not counted. `Init` becomes nested loops that drain. A filtered set, as in CoffeeCan's `Init`, is never made as a whole.

### Which checks are skipped

- **Action constraints are never skipped** (`action_constraint_unwritten`, `action_constraint_other_variable`).
- **A state constraint or an invariant is skipped only when both hold:** it has no effect such as `PrintT`, and the step wrote no leaf in its full read set. The source passed it, so it still holds.
- **The full read set** has every leaf that any part can read: indices, bounds, and the bodies of operators and `LET`. An index that is not known reads the index and every part of the function (`invariant_reads_index`). The compiler notes the bits that a test reads while it compiles it. Where the test asks, the evaluator goes on, so there every variable counts that the text names.
- **A test that the shapes decide is dropped**, such as `x \in 0..3` for a `NUM 0..3`, and a flag is not set when what the step writes already makes the test true.
- A write counts also when it writes the old value.
- An invariant with an effect is flagged on every entry and goes to `CHECK` each time (`print_in_invariant`).
- Initial states and successors made by the evaluator carry all flags.
- **An entry outside the constraints has flags of its own**, worked out before the first constraint. A constraint or an ask behind it may show that two values can be compared, but not for an entry that left before (`outside_second_constraint`).

Closed quantifiers are unrolled, so each instance has its own read set. There are 29 flags. When there are more instances, neighbours share one. The lookup tests eight flags at a time. In `\A f, s : ~(P(f) /\ Q(s))`, code for `Q` stands behind one test of `P(f)`, when neither can ask.

### A successor that equals its source

It is counted and not looked up, when no step property or liveness needs the edge. **The compiler sets `SAME` only where it knows this without a test**, as in `UNCHANGED vars`.

A comparison for every successor was asked for and measured. It loses: Commit goes from 45.7 to 48.0 ms, and MCLamportMutex from 116 to 129. The slot and the stored state of the source are prefetched like any other, so there is little to save. SlushSmall may differ, so step 5 measures it again.

## 7. The table

Between two lookups Blood makes room and grows the table fourfold when it could pass half full. A slot is chosen by the upper 32 bits of the hash, so the last step only doubles it to 2^32 slots. When that one is half full, the run ends with "out of memory". Slots are in the order of the hash bits, so growing walks both tables in order. Tables ask for 2 MB pages.

**Two layouts.** `visit.layout` decides, and `lookup` and `grower` both take its answer.

- **State numbers in the slots** work for every state size and are what liveness needs.
- **States in the slots** save the second cache miss for each known state. The search uses this layout when a state is one word of at most 63 bits, there are no key words, and no property is checked over edges, so nothing needs the number of a known state. Bit 63 marks a used slot. A new state still gets its number and its parent.

| Model | Budget | State numbers in slots | States in slots |
|---|---:|---:|---:|
| Commit | 45.7 ms | 45.7 ms (44.2-49.3) | 35.2 ms (34.7-36.5) |
| Philosophers7 | 3,270 ms | 2,179 ms (2,131-2,298) | 1,906 ms (1,797-1,954) |

A second run gave 48.3 against 35.4 ms and 2,488 against 2,055 ms. The compiler may take 1.25 times as long as code written by hand, so Commit takes up to 57 ms with state numbers and 44 ms with states in the slots.

## 8. What comes later, and where

| Feature | Where it attaches |
|---|---|
| Sets with more than 256 possible members as bits | `infer.blood`: a short first search could give the list of members that are met. MultiPaxosSmall would gain most, because each of its messages is a call now |

## 9. Tests

**`-engine=ic` is the default,** and `-engine=off` leaves the search to the evaluator. **`blood-tla -engine`** searches with the engine, and **`blood-tla -compare`** does each step again as the old search does it. It compares the number and order of the successors, the packed words, the full values, `OUTSIDE`, the number and parent of each new state, and each invariant on each new state, whether it was skipped or not. An entry with `SAME` must equal its source. It works in the order of the search: each successor is stored and checked before the next one is made, so strings are met in the same order. An error, output or a new string in the step means that the code has to ask before the next successor. That is decided when an entry behind that place is looked up, or when the source is closed. The first difference ends the run with status 99.

Letters choose the way, as in `-compare=ftp`: chunks of 1, a buffer of 3 entries that drains in the middle of sources, asks planted in one state in eight, invariants in a helper, state numbers in the slots, the shapes that are found, and shapes that are too small at first. `src/compare.blood` lists them. With `f` the initial states and the successors go through generated code: a helper has the evaluator make them, and the code writes the entries, drains, and asks where a compiled action would. A number after a comma stops the run after that many states, as in `-compare=f,20000`.

**`python3 test/driver.py PROGRAM`** runs a folder of specs in every way. The output of each `-engine` and `-compare` run must be that of the old search, byte for byte. One process runs one way, because a violation or an error ends it.

| States | When |
|---|---|
| Every reachable state of the semantics specs, the random specs and small configurations of the 25 models | every change |
| The first 20,000 states of the published configurations | every stage |

**`python3 test/sets.py PROGRAM`** does the same as `compiled.py` with specs full of sets: filters, maps, `CHOOSE`, `UNION`, `SUBSET`, sets of sets, of records, of tuples, of sequences and of far numbers, ranges that start far away, errors that depend on the order of the members, `CHOOSE` of a single witness, and invariants on constant sets with a rule that may print. It has its own rules and planted faults.

**The letter `c`** compiles the actions and invariants, as in `-engine=ic`. **The letter `q`** makes every sequence a held value, as in `-engine=iqc`. **The letter `u`** does the same for every set, as in `-engine=icu`, so that what is said about sets is also tested on stored ones. **The letter `k`** has a helper work out every key, as in `-engine=ick`. **The letter `a`** gives each question about a step a function of its own, as in `-engine=ica`, see section 14. **The letter `b`** leaves no room for the functions that the evaluator can replace. **`python3 test/compiled.py PROGRAM`** writes random specs that take many steps and compares them in the ways of `driver.py`. Among the variables are held ones with values of two kinds, records and tuples with sets that TLC does not list, numbers near 32 bits, and sets of more than 64 members. Some operands are no booleans, some sets cannot be put in order, operators get actions and conditions as arguments, and invariants read one or two variables. With `--properties` they also have fairness, properties of steps, eventualities and `ENABLED`. With `--rules` it runs the specs that hold the rules of section 4 and compares how many states asked with the number written there. A rule that only holds because the code always asks proves nothing.

**`python3 test/sequences.py PROGRAM`** does the same for sequences and held values, with random specs and rules of its own. Among them are sequences in several words, sequences of sets and of records, and membership in functions on another domain. Each rule has a number for packed and one for held sequences. Its planted faults are all in one program: each has a copy of the one function that it changes, and the letter `z` with a number takes that copy. Each fault is caught by a spec of the rules, by its count or by its answer, because a random spec that catches it may be another one tomorrow. Specs that take the evaluator more than two seconds are left out, and `--all` runs them. So 45 faults need one build.

**`python3 test/recalled.py PROGRAM`** does the same for operators that use themselves, functions whose domain changes, bags, stored sets with their filters and loops, and records or model values in one variable. A few operations in each hundred are ones on which TLC fails. Its operators read variables of both states and are used in several branches of a step, in invariants and in constraints, and a few specs have a search that makes the step too large for the first try, 70 variables more, or a stored set of 65 members.

**All random specs have to run for some steps.** Before, half of the specs of each generator generated at most 4 to 8 states and tested little. Now the first of ten seeds is taken whose spec generates 40 states, or fails after ten. One in five stays as it is. With this and the operators above, 300 specs notice 11 to 13 of 27 mistakes that a reviewer had planted, by the seeds, where 5 were noticed before (`-engine=ic`).

**`python3 test/shapes.py`** takes the semantics specs, the models and random specs. The search for shapes must change no byte of the output (`-shapes find`). The search by the engine on these shapes must give the old output (`-engine=i`), and its restarts are counted. Every value of the first 20,000 states must come out of its bits unchanged, and no two states may have the same bits (`-shapes check`).

**`python3 test/engine.py`** builds the test program and prints one line for each check: single operations on edge values, random programs as machine code and in an interpreter of their own, a million calls, leaving a helper, closed parts, output after a restart, shapes, and the lookup against a slow one. It also compares the shapes found for the specs of `test/engine/infer` with those written there, and runs `compiled.py`. `--faults` plants the faults of each group in one program, as changed copies of their functions. The letter `z` with a number picks one, for the shapes, the constants and the driver the option `-fault`, and for `tape`, `x64`, `link`, `shape`, `visit`, `mem` and `eval` an argument of the test program. Only the programs with faults have these. A fault outside a function gets a build of its own, and one whose text is no longer in the sources fails also without `--faults`. Each must be noticed.

**Planted faults in the driver and the compiler** must fail in `-compare`: a missing guard, two choices swapped, `<` for `<=`, a write left out, a missing write check, a flag not set, a wrong parent, a constraint ignored, a skip count of 0, an action constraint that is forgotten after an ask, and an ask that does not look up earlier sources first.

**What falls back** is counted and printed with `-stats`: sources expanded by the evaluator, entries checked by it, restarts, drains and helper calls. For the stage 2 models the first three are 0.

## 10. The stage 2 models

Budgets are TLC's time on the same VM (Zen 4, CPU 7 for us, 4 CPUs for TLC) divided by `budget.txt`. Measured times are medians of 15 whole processes, with the middle half of the runs in brackets. They include every invariant and the stored parents.

| Model | Shapes | Words |
|---|---|---:|
| DieHard | `big` NUM 0..5, `small` NUM 0..3 | 1 |
| Commit | `participantState` 7 x ONE of 4, `coordinatorState` ONE of 2, `prepared` BITS 7, `messages` BITS 9 | 1 |
| SlushSmall | `pick` 3 x ONE of 3, `pc` 7 x ONE of 3 to 6, `sampleSet` 3 x BITS 2, `loopVariant` 3 x NUM of 8 bits (guess), `message` BITS 27 | 2 |
| SlidingPuzzles | `board` SMALL, at most 10 of BITS 20 | 4 |
| MCLamportMutex | `clock` 3 x NUM 1..7, `req` 9 x NUM 0..6, `ack` 3 x BITS 3, `crit` BITS 3, `network` 6 x SEQ of 3 from ONE of 8, and 3 x ONE of 1 on the diagonal | 2 |
| the same, stored queues | `network` 9 x HELD | 6 |
| CoffeeCan1000 | `can` FCN of two NUM 0..1000 | 1 |
| Philosophers7 | `phase` 7 x ONE of 3, `owner` 7 x NUM, from 0..7 to 5..7, `meals` 7 x NUM 0..2 | 1 |

`infer.blood` finds these. Three are narrower than the ones the probes used. SlushSmall has no message to a process of the sender's own host. In MCLamportMutex no process sends to itself, and the constraint on `clock` keeps 7 out of requests. That saves a word, but the times below were measured with three. In Philosophers7 fork 2, for example, can only be held by seats 1 and 2.

| Model | Budget | Time | ns for each generated state |
|---|---:|---|---:|
| DieHard | 2.9 ms | estimate 1.3-1.6 ms; the evaluator takes 0.98 | - |
| Commit | 45.7 ms | **measured** 35.2 ms (34.7-36.5) with states in the slots | 15 |
| SlushSmall | 117 ms | **measured** 57 ms (54-65) | 35 |
| SlidingPuzzles | 31 ms | **measured** 46 ms (46-51), over the budget | 570 |
| MCLamportMutex | 232 ms | **measured** 116 ms (110-125) | 42 |
| the same, stored queues | 540 ms | **measured** 231 ms (225-238) | 85 |
| CoffeeCan1000 | 240 ms | **measured** 82 ms (78-89), with all its properties; the hand-written C program takes 97 (92-100) | 41 |
| Philosophers7 | 3,270 ms | **measured** 1,906 ms (1,797-1,954) with states in the slots | 23 |

- **The estimates are weaker than they look.** The first version of this document gave Commit 25 to 30 ms, from a hand-written program that takes 18. The probe takes 2.6 times as long as that program. The estimates for SlushSmall, SlidingPuzzles and CoffeeCan1000 now allow for 2 to 2.6 times their hand-written programs. SlushSmall may have no room either.
- Reading `Len`, `Head` and the fields of stored messages inline instead of by calls takes 231 ms instead of 239 (225-251). That is 3%, and the ranges overlap.
- An earlier round on a busier VM gave 65 ms for Commit, 144 for MCLamportMutex and 2,387 for Philosophers7. Compare only runs of one session.
- **On the published machine** TLC ran 1.3 to 2 times faster than here. If our code gains a factor of 1.3 there, which is a guess, Commit takes 35 ms of 27 with state numbers and 27 with states in the slots. Philosophers7 takes 1.68 s of 1.79.
- **Writing the code** takes 0.23 ms for Commit and 0.32 ms for MCLamportMutex (2,355 operations, 17 kB). Finding shapes and making operations from the spec are not in that number.
- **Finding the shapes** takes 0.31 ms for DieHard, 0.99 for Commit, 1.61 for MCLamportMutex and 4.29 for MultiPaxosSmall, the slowest of the 25. Before the analysis put back everything it kept, the same session gave 0.24, 0.77, 1.27 and 3.34. All 25 models together went from 29.3 to 35.2 ms, and each takes 1.23 times as long on average (geometric mean). GameOfLife lost most, from 1.09 to 2.07 ms, because its kept definitions are worked out again after each closed part. These are means of two medians of 21 processes each, old and new in turn, on the idle VM. Single runs took up to 10.5 ms, for the old program 10.0. Preparing the calls between Blood and generated code takes 0.2 ms more, once.

**What the compiler reaches.** Whole processes on the VM, CPU 7, in one session: medians of 31 runs, 51 for DieHard and 7 for Philosophers7. TLC ran 5, 3 and 1 times.

| Model | Compiled | Probe | TLC | Shapes, operations, code |
|---|---:|---:|---:|---|
| DieHard | 2.7 ms | - | 833 ms | 0.22, 0.07, 0.08 ms |
| Commit | 52.7 ms (48.6-60.3) | 56.3 ms (51.8-62.0) | 9.65 s | 0.73, 0.53, 0.13 ms |
| Philosophers7 | 2.38 s (2.36-2.44) | 2.29 s (2.23-2.37) | 316 s | 0.81, 0.50, 0.16 ms |

A second round gave 47.4 against 48.0 ms and 2.55 against 2.52 s. The VM was slower than in the sessions above, for the probe too, so only the times of one session can be compared. Commit takes 231 million instructions against the probe's 223, and 1.85 million mispredicted branches against 2.35. Philosophers7 takes 10.2 against 9.6 thousand million, and 103 against 106 million.

**Sequences and held values.** MCLamportMutex on the same VM, idle, all in one session: medians of 21 whole processes in turn, and 2 runs of TLC.

| Form | Compiled | Probe | TLC divided by | Instructions, against the probe's |
|---|---:|---:|---:|---|
| Packed queues, `-engine=ic` | 125 ms (116-136) | 115 ms (110-136) | 128 | 849 against 736 million |
| Held queues, `-engine=iqc` | 236 ms (226-267) | 196 ms (190-221) | 67 | 1,786 against 1,386 million |

TLC took 15.9 s. Two sessions before gave 124 and 239 ms against 116 and 198, and 124 and 240 against 119 and 203. Packed queues mispredict 5.6 million branches against the probe's 6.4, held ones 6.4 against 7.7. The held form has more instructions because it tests the kind of each value that it reads, which the probe leaves out. In both forms the evaluator expands no state and checks no entry, nothing restarts, and the counts are those of TLC.

**Sets.** On the same VM, idle, all in one session: medians of 31 whole processes, and 3 and 5 runs of TLC. The C programs are written by hand for these two models.

| Model | Compiled | C program | TLC | Budget | Instructions, against C | Mispredicted branches | Cache misses |
|---|---:|---:|---:|---:|---|---|---|
| SlushSmall | 56.8 ms (54.4-65.2) | 39.8 ms | 9.12 s | 117.0 ms | 306 against 170 million | 3.22 against 2.25 million | 0.52 against 1.10 million |
| SlidingPuzzles | 46.5 ms (45.6-51.1) | 7.7 ms | 2.12 s | 30.7 ms | 298 against 26 million | 0.64 against 0.32 million | 0.13 against 0.06 million |

SlushSmall is at 161 times TLC and SlidingPuzzles at 46. **SlidingPuzzles misses its budget because of the number of instructions**, not because of branches or memory. By a profile of an earlier build, about 20 ms go to the generated code, 4 to the evaluator that runs the 117 steps of the trace again to say where each comes from, and 5 to 8 to shapes and code. In the generated code no operation takes more than 2%. It goes through the ten pieces four times for each move: to find the piece, to see that no other has it, to see that the new place is free, and to put the piece in order. The C program needs none of that, because it knows that pieces never overlap.

**Of the 25 models, 22 run every step as machine code with their published configs.** The evaluator expands no state in them, and checks an entry only to report a violation. Without its temporal formula DiningPhilosophers and TokenRing run without the evaluator too, and in ReplicatedLogLive it expands two states, one for each restart with wider shapes. `-compare=ic,20000` finds no difference in the 22.

No line of a published config stops any of the 25. ReplicatedLogLive has a VIEW and temporal properties, so the old search does it alone (section 15).

### All models with their published configs

Whole processes at commit c677451, one session on the VM with a load of 1.1 to 6.6: medians, with the upper quartile in brackets. The budget is how many times as fast as TLC a model has to be. The counts and exit statuses are those of TLC.

| Model | Ours | TLC | TLC divided by ours | Budget |
|---|---:|---:|---:|---:|
| Queue | 3.3 ms (3.6) | 0.8 s | 239 | 101 |
| GameOfLife | 16.5 ms (17.7) | 11.8 s | 712 | 906 |
| Sailfish | 168 ms (173) | 45.8 s | 273 | 92 |
| Philosophers | 13.5 ms (14.1) | 2.3 s | 171 | 116 |
| SlushSmall | 52.0 ms (53.8) | 8.0 s | 154 | 78 |
| Commit | 35.5 ms (36.9) | 7.0 s | 199 | 163 |
| MCbtree | 142 ms (146) | 34.3 s | 242 | 120 |
| NanoMedium | 173 ms (180) | 22.2 s | 129 | 100 |
| MCBakery | 72.3 ms (83.7) | 12.1 s | 167 | 75 |
| MCLamportMutex | 106 ms (108) | 17.8 s | 168 | 70 |
| BinarySearch | 16.6 ms (18.6) | 3.1 s | 185 | 45 |
| ACP_SB | 8.3 ms (9.0) | 1.7 s | 201 | 46 |
| EWD998PCal | 730 ms (748) | 43.6 s | 60 | 42 |
| CoffeeCan1000 | 79.2 ms (90.2) | 48.9 s | 617 | 207 |
| FastPaxos | 424 ms (454) | 42.5 s | 100 | 74 |
| MultiPaxosSmall | 788 ms (818) | 27.3 s | 35 | 68 |
| DieHard | 2.0 ms (2.1) | 0.7 s | 325 | 205 |
| SlidingPuzzles | 25.5 ms (27.6) | 2.5 s | 98 | 69 |
| CheckpointFailure | 206 ms (211) | 22.8 s | 110 | 87 |
| Deadlock | 2.1 ms (2.2) | 0.7 s | 312 | 135 |
| PaxosCommit | 1,193 ms (1,228) | 148.4 s | 124 | 167 |
| Philosophers7 | 1,655 ms (1,755) | 201.0 s | 122 | 64 |

The geometric mean is 173. **3 of 22 miss their budgets:** GameOfLife, MultiPaxosSmall and PaxosCommit. DiningPhilosophers, TokenRing and ReplicatedLogLive are refused for a temporal formula.

**PaxosCommit spends most of its time on tests that change nothing.** Its step function takes 80% of the samples in generated code, and the lookup 16%. `\E m \in msgs : m.type = "phase1a" /\ ...` is written out for each of the 90 possible messages, in two actions for three acceptors. That makes 540 copies. In 510 the type is known to be another one, so the copy makes no successor, but the test whether the message is there stays. Both of its ways lead to the next operation. These tests take 55% of the samples in generated code, or 65% with the operations that only prepare them. The program before stage 3b wrote them too. A copy that makes no entry and asks nothing could be taken back; that is not done yet, and what it would gain is not measured. (7,980 samples of two runs, on another machine under load.)

**CoffeeCan1000 with its properties**, whole processes on the quiet VM in one session: 25 runs of ours, 3 of TLC, which takes 49.6 s, 603 times as long. Two sessions before, with more load, gave 76 and 80 ms against 87 and 92 for the C program. On another machine it takes 70 ms, and 20 without the properties, so most of the time is the edge list, the labels and the components. Commit and Philosophers7 get the same operations, spills and bytes of code as before step 8, and take 39.6 against 38.5 ms and 2.00 against 2.11 s. After sets that depend on the state were merged, a session with a load of 0.1 to 1.7 gave 82.5 ms (77.9-103.9) for ours, 99.8 (94.7-112.0) for the C program and 56.9 s for TLC, 690 times as long. One run of each program in turn gave 51.2 against 52.7 ms for Commit (42 pairs) and 2.04 against 2.05 s for Philosophers7 (14 pairs), with 10.21 thousand million instructions in both.

## 11. Order of work

| Step | Files | Ends when |
|---|---|---|
| 1. Operations, encoding, calls. **Done** | `tape.blood`, `x64.blood`, `link.blood` | `test/engine.py` passes, and notices every planted fault |
| 2. Shapes. **Done** | `infer.blood`, `shape.blood`, `show_shapes.blood` | every value in the first 20,000 states of the 25 models goes in and out unchanged, and the shapes above are found. PROPERTY and SYMMETRY are left out while states are collected. |
| 3. Driver, restart, `-compare`. **Done** | `drive.blood`, `compare.blood` | all stage 1 tests pass with every variable `HELD` and the evaluator making each successor. Fixtures drive each exit, each cursor and a restart that prints. |
| 4. Numbers, names, functions, basic `BITS`. **Done** | `code.blood` | `-compare` passes on the specs it covers; DieHard, Commit and Philosophers7 have no asks; the report below |
| 5. Sets: filters, `SMALL`, sets that are built. **Done**, but SlidingPuzzles misses its budget | `sets.blood` | SlushSmall and SlidingPuzzles are correct with no asks |
| 6. `SEQ`, `HELD`, helpers. **Done** | `seqs.blood` | MCLamportMutex is correct in both forms; the same report |
| 7. Guesses that fail | `shape.blood`, `search.blood` | specs with a false type invariant, a sequence longer than its cap, and a number past 8 and 32 bits give TLC's answer and output |
| 8. Step properties, `ENABLED`, weak fairness. **Done** | `live.blood`, `EDGES` in `visit.blood` | CoffeeCan1000 and its four changed models give TLC's answers |
| 9. Budgets | `tools/projection.py` | all eight rows are measured |
| 10. All temporal formulas. **Done** | `formula.blood`, `live.blood` | `test/liveness.py`: TLC, the definition, both searches and the general way agree on 1,200 random specs; all 25 models give TLC's answers |

**The report of steps 4 and 6:** whole-process times; the split between finding shapes, making operations and writing code; and the numbers of operations, spills and asks. The time for each generated state is at most 1.25 times that of the probe in the same session. That is 44 ms for Commit, 2.38 s for Philosophers7, and 145 and 290 ms for MCLamportMutex.

Steps 2 and 3 run side by side. Basic `BITS` is the union, difference and intersection with closed sets, membership of a known member, `\subseteq`, and equality. Steps 5, 6 and 8 run side by side after step 4. Step 7 needs step 4 and touches no file that 5, 6 or 8 write.

## 12. What the probes proved, and what they did not

| Proven by a run | How |
|---|---|
| The contract of sections 5 and 6 | 111 runs of the comparison on small configurations of Philosophers, LamportMutex and Commit, with the modules in `src/`, none different: chunks of 64 and 1, drains in the middle of a source, planted asks, planted undecided checks, all of them together, both table layouts, an action constraint, stored queues |
| Deadlock and violation at the right entry | the same generated and distinct counts as the stage 1 checker, in 28 of those runs |
| A restart with a wider shape | `meals` with one bit at first, also with asks and drains, and with a state that grows from one word to two |
| Whole searches | TLC's generated and distinct counts and depth for Commit, MCLamportMutex and Philosophers7 |
| The comparison finds faults | eleven planted faults, all found, among them an action constraint that is forgotten after an ask |
| The parts in `src/` | `test/engine.py`: 33,792 results of single operations, 20,000 random programs, a million calls, a million helpers of which a third give up, 600,000 closed parts, 10,000 random shapes, and 770 runs of the lookup with every exit, also with states whose hashes collide. It notices all 30 planted faults. |
| Output that is not repeated | a program that starts the same output again three times, and searches that restart after they have written something |
| The driver in `drive.blood`: its exits, asks, drains, restarts, reports and counts | `test/driver.py` in 19 ways on `test/semantics`, and the same comparison on random specs and on the models without a temporal property |
| Operations made from a resolved action | `test/compiled.py`: 1,200 random specs with 759,000 states and 19 million successors, 1% of the states expanded by the evaluator; the specs that hold the rules of order; all 38 planted faults noticed |
| Sequences and held values | `test/sequences.py`: 1,625 random specs in the ways `ic`, `ictp`, `iqc`, `icm`, `c` and `rcp`, with 38 million successors compared in all ways together, none different. 96 of the specs were too large to compare. In the way `ic` 93% of the states run as machine code, and 88% in the mean of the specs with at least 20 states. 48 rules, each compared with TLC in both forms; all 45 planted faults noticed |
| Sets that depend on the state | `test/sets.py`: 1,625 random specs in the same ways, with 82 million successors, none different. The evaluator had no answer in time for about 36 of them. In the way `ic` nearly all states run as machine code, but a few large specs decide that number: the mean of the specs with at least 20 states is 88%. 75 rules, each compared with TLC; all 57 planted faults noticed. These counts are from before recursion and stored values were compiled; 2,000 more random specs of both kinds on the merged code found one wrong answer, in the membership of a filter of a stored set (`sets_in_filter_of_stored`) |
| Keys, for a VIEW and for SYMMETRY | the 130 specs `sym_*` and `view_*` that came with them, and 1,600 random specs with a VIEW, SYMMETRY or both. TLC and `search.blood` agree on all but 10 of the random ones: 7 differ in the same way without keys, after an error in an invariant or in a value, and TLC did not finish the other 3 in a minute. The engine and `search.blood` agree on all of them in 2 to 4 ways. 63 rules, all 39 planted faults noticed. After the fixes of the review, 1,004 new random ones were compared with TLC: 998 agree, and 6 differ in the same way without keys. In 282 random symmetric specs, Python counted 15,364 classes in TLC's states without SYMMETRY, and both searches have as many states. The four models and 15 changed forms of them give TLC's answers in both searches. |
| Compiled searches give TLC's answers | with the fixes of step 3: 1,564 of 1,584 semantics specs, where the other 20 use what stage 1 refuses, 300 random specs, and 16 of the 18 models without a temporal property, where the other two use SYMMETRY |
| Initial states one at a time | the first version's probe E |

| Operators that use themselves, functions whose domain changes, bags, stored sets | `test/recalled.py`: 1,000 random specs in the ways `ic`, `ictp`, `c`, `rcp`, `iqc`, `icm` and `icu`, none different; 180 rules, each compared with TLC |
| Filters of stored sets | 87 specs, `held_filter_*`, one or more for each operator that takes a set, 37 of them with more than 64 members, compared with TLC. The first version tested `x \in {y \in S : p}` on all of `S`, and 1,000 random specs did not show it, because their sets had a bit for each possible member. The letter `u` and records made from a number that changes came from that. |

Not proven:

- That no ask is missing. The random specs and the planted faults look for one, but nothing proves it for every spec.
- That a description covers every value a step can make. The runs above found no counterexample in the 25 models, but nothing proves it for every spec. The write check is what makes the answer right.
- A compiled `Init`. Initial states go through generated code only in the way `f`.
- The exit status when a property of whole behaviours fails in the same state as something else. TLC's status then depends on where it finds the second error. In 3 of 1,115 random specs with many errors ours is 255 or 13 and TLC's 75. The verdict is an error in both.
- The key of a VIEW whose shape grows, which `keys.put` handles. No spec reaches it: none of the 68 specs of `test/semantics` with a VIEW in 35 ways, and none of 1,378 others.
- A sequence against a function on model values: TLC fails for `<<1>> = [x \in {m1} |-> 1]` but not for `[x \in {1} |-> 1]` in the place of `<<1>>`. The value store has one value for both, so ours compares them in either case.
- Maps that give a nested function one argument twice: `sym.blood` finds that error at once, TLC only when it compares that function.
- That a trace of a loop is as short as TLC's. It is a real one, and it breaks the properties that the message names.
- The speed of held values when there are many different ones. The table of remembered results has 8,192 places for each operation, and MCLamportMutex needs 166. A result that is not there costs a call.
- That the operations for sets are fast on other specs. Only SlushSmall and SlidingPuzzles were timed against C programs.
- Rows of members that are sequences. Such a set asks as soon as two of them have to be put in order.

## 13. Traps in Blood

- `op`, `raw` and `resume` are reserved words.
- A `static` that holds a function is null when the program starts, whatever its initial value says. Set it before the first call.
- When two modules name one function as a value, the compiler may write its wrapper twice, and clang refuses the program. Name it in one module.
- `&mut` on a variable that holds a function value allocates, and `build.sh` refuses it.
- A program finds its modules only in its own folder, so `build.sh` copies a test program and `src` together.

## 14. Properties

`live.blood` takes the config's `PROPERTY` lines apart by TLC's rules (`processConfigProps` in its SpecProcessor), for both searches:

| Part of a property | Becomes | When it fails |
|---|---|---|
| `[]P` | an invariant, after those of the config | status 12, "Invariant" |
| `[][A]_v` | a test of every step, also one to a known state or outside the constraints | status 13, "Action property" |
| `P` by itself | a test of each initial state, after the invariants | status 13, "Property ... by the initial state" |
| anything temporal | cases, below | status 13, "Temporal property", or 12 when a finite behaviour is enough |

`/\` and `\A` over a constant set are split, and names, operators with arguments and `Spec => P` are followed. A part without a name is named by its place. One member of a set is given to a formula as `\E x \in {v} : ...`, so nothing else has to know about it.

### From formulas to cases

`live.formula_of` turns the temporal parts and the fairness into formulas, as `astToLive` of TLC's Liveness does. A part without anything temporal becomes one **predicate** or one **action**. A constant one is worked out at once, and an error there has status 255. What TLC refuses is refused with its status: `<=>` and `CASE` over temporal formulas, `\E` over a set that depends on the state, a temporal formula in a parameter inside `[]` (255), and actions other than in `<>[][A]_v` and `[]<><<A>>_v` (255).

Three things follow TLC in more detail:

- **A condition of an `IF`, and the set of a quantifier, are simply tried without any state** (`has_a_value`). When that gives a value, only one side counts. Any error means that the condition is not known yet. So `IF 1 = 1 \/ x = 0` takes its first side, and a recursive operator with such a condition ends. This needs a run of the evaluator that an error can leave, `link.attempted`, also in the search by the evaluator.
- **When a property is taken apart, one kind of error counts and the other does not.** For the set of a `\A` TLC catches its `TLCRuntimeException` there, which is our class `E_SPEC` with status 75, and leaves the property whole. Then the error comes at an initial state, or never when there is none. An `EvalException`, such as a division by 0, ends the run with status 255. That holds also for a set that mentions the state. Where TLC makes a formula of an expression it catches both.
- **A part is worked out with the names around it** (`around`): each `LET`, choice and call that led to it. A call of an operator from a `LET` becomes `LET op(p) == part IN op(argument)`. So an argument is worked out only where it is used, and it can be an action or an operator.
- **An operator that is passed as an argument is opened** where its parameter is called (`meant`). The names in it are those of the place where it was passed. When one of them is bound again on the way, the part is not opened, and a temporal formula in it is refused with status 75.

`formula.blood` does the rest, in TLC's order: the fairness and the denied properties are joined, `~` is pushed inside, constants go, and what is left is brought into its disjunctive normal form. When nothing is left, that is a tautology, status 77. Each disjunct is a **case**, with

- a formula for a **tableau**, made of `[]`, `<>`, `/\` and `\/` over predicates. TLC's construction (Manna and Pnueli) is copied step by step, because it decides which predicates are worked out and when;
- what holds **in every step from one on**, from `<>[]`;
- what holds **again and again** of a state or a step, from `[]<>`. `WF_v(A)` is `[]<>(~ENABLED <<A>>_v \/ <<A>>_v)`;
- **strong fairness**. TLC writes `SF_v(A)` as `<>[]~ENABLED <<A>>_v \/ []<><<A>>_v`, which gives two cases for each condition, so 2^n for n of them. Here it stays one part of one case.

Cases with the same tableau formula are one solution and share its graph.

### Is there a behaviour that fits a case?

The general way: `combine` builds the graph of all pairs of a state and a tableau node, where the predicates of the node hold in the state. Repeating a state is an edge like the others. A case fits when a component of this graph, cut down to the states and steps that `<>[]` allows,

1. has a node that keeps each promise: no `<>p` is only put off;
2. has a state or a step for each part that holds again and again;
3. has a step for each strong fairness whose action is possible somewhere in it. When it has none, the states where the action is possible are taken out, and what is left is cut into components again.

**The fast way needs no pairs.** When every way through the tableau ends in one node after one step, and there is no promise, the graph of the states is enough: the first state passes a first node, and all others pass the last node. That covers `<>P`, `[]<>P`, `<>[]P` and all fairness. The components of the whole graph are found once for all those cases. When a case has weak fairness of the whole `Next`, only a state without a step to another one can stay for ever, and those states are listed once. The letter `g`, as in `-engine=icg`, turns all of this off, so a test can compare both ways.

The trace is the shortest way to the component, then a loop through a witness for each need. States that only repeat the one before are left out of it. The names in the message come from the definition of each property on this trace, as in TLC (`findViolatedProperties`), and so does a last check that the trace is fair: `-compare` says `DIFFERENT` when it is not. For this the evaluator works out each condition where the property asks for it. The labels are of no use here: a search works out only what it needs, also after an early stop, and a label does not tell what that was.

**A finite behaviour can be enough.** `[](P => []Q)` without fairness is broken as soon as a state shows it, whatever comes later. TLC notices that while it searches, but only when it finds a tableau node for a state that it has expanded before. Then it stops with status 12, a trace without a loop, and the counts of that moment. `combine` goes through the states in TLC's order to find that moment, and `count_until` works out the counts. An error that comes later in the search is not reported, as in TLC.

**With a VIEW or SYMMETRY** edges lead to points, see the end of section 15. Of several steps to one place TLC keeps the first that fits, and `is_kept` does the same.

### Errors come at TLC's time

TLC works out the parts of a property when a state has all its successors: for each step the parts about steps, for the state those about states, and for each tableau node and each successor the predicates of the node, one after the other until one is false. The state itself counts as its last successor, and equal successors count once. For an initial state only the first nodes are looked at, before the invariants. An error there has status 255, or 14 for `Assert`. A deadlock comes first. After an error in `Next`, a constraint or a step property TLC still does this work, and a second error changes the status to 255, or 13 for a step property.

**An error can count twice.** After an error in `Next` or a constraint TLC still closes the state in the graph of each tableau. When the step that stays there leads to a new node, TLC makes the successors once more, and the same error comes again. It then closes the state another time to say where that was. When that leads to a new node too, the status is 255 and not 75 (`comes_again`). It stays 75 when the error came out of a value, or when TLC has found by then that a finite behaviour is enough.

- The evaluator does all of it for each state that it expands (`live.close`, `live.first`). Each fact is worked out once, except when something in it prints. Then it is worked out as often as TLC does it.
- **Generated code does only what can ask,** while it makes the successors, and only to ask. `look_at_behaviours` finds out which predicates and actions those are. Then the evaluator takes the source and finds the error in its place.
- **Long copies of it stand apart.** Each entry in the code has a copy of what a step can be asked, where most of it is decided by what is known there. With many entries and many fair actions the copies pass the size limit, and then the evaluator did every state. So when the copies take more than 20,000 operations, the step is written again without them (`APART`), and each condition becomes a function that goes through all entries of the buffer. The driver runs them between expand and lookup, and before each drain (`first_asking`). That is early enough, because TLC works these conditions out when the state has all its successors. The rules:
  - Each function has the size limit for itself, so one that is too large does not take the others with it. All of them together have a limit on their operations (`MOST_APART`) and on the room for code, half of the area. **At either limit nothing ends: the question is left to the evaluator.** A question about a state then asks at once for every state, and one about a step for every state that has a successor (`apart_too_much_together`). A function for an operator that uses itself has the same limit on room, and its call is remembered instead. So does the code for labels, and the evaluator then does them. The letter `b`, as in `-engine=icb`, leaves all of these no room, so that every spec goes this way.
  - The first entry that asks is treated like one whose key asks: what stands before it is looked up, and the evaluator takes over its source.
  - An entry outside the constraints is not asked about (`apart_outside_is_not_asked`), and a source without entries is passed by (`apart_error_in_third_successor`).
  - After an ask fewer sources are expanded ahead, down to one, because those behind it are expanded again.
  - The letter `a`, as in `-engine=ica`, does this for every spec.
- The rest needs no order. After the search, code goes through the stored states and writes a **label** for each, with one bit for each predicate. Whether a step is one of an action is worked out only where the check needs it.
- A whole `Next` as fairness condition is not even looked at for errors: making the successors has found all that there are. That is only right when any two values of a variable can be compared, so not with a `HELD` variable, and when `v` is nothing but variables. A branch can also give a variable a value of another kind and then be false, as in `f' = 1 /\ y < 0` where `f` holds sets. No state has such a value, but TLC compares it with the `f` of each step. So a step asks when it comes to such an assignment (`of_another_kind`, `code_other_kind_in_next`). Only the kind of the whole value is looked at, not that of its parts.

### `ENABLED`

An `ENABLED` that uses up more than half of the room for a function and still does not fit asks at once from then on (`LARGE_ENABLED`), also when the search starts again. `go_possible` walks the action as `step` does, with an empty successor, and jumps to a label where `finish` would stand. Unset variables do not matter there, and the rest of a conjunction is not one condition, as in `eval.enabled`. Under a prime, and in `Init`, names mean the state that is being made. A variable of it without a value asks.

### `ENABLED` in an instance

`A == INSTANCE Abs WITH a <- e` puts `e` in the place of `a`, but not everywhere. By the definition of TLA+, `ENABLED N` asks for values of the primed variables **of the module where it stands**. So in `Abs`, `ENABLED (a' = 1)` holds, also when `e` is `0` or `x % 2`. Fairness contains an `ENABLED`, so `A!Spec` depends on this in every refinement.

TLC keeps a chain of what was put in (`Context`), and `ENABLED`, `WF` and `SF` add a **mark** to it (`Context.branch`). This is the rule that we copy, also where it is not what the definition says:

1. **Without a prime every variable is substituted**, before and after the mark. `a` is `e` in the state that is looked at.
2. **Under a prime a variable is only substituted by what was put in after the mark.** An instance around the `ENABLED` came before it, so `a'` is a variable of its own. An instance that is entered inside, as in `ENABLED A!N`, came after it, so `a'` is `e'`. When `e` is not a variable that has a value by then, that is an error, status 255.
3. In an instance of an instance both can hold for one name: `b <- c + 1` inside the mark and `c <- x` outside make `b'` the same as `c' + 1`, where `c'` is a variable of its own.
4. **What was given a name before the mark is worked out as if there were none.** This holds for an argument, and for what a `LET` defines without parameters. With `Can(p) == ENABLED (p' = 1 /\ a' = 2)`, `Can(a)` looks for a value of `x` and one of `a`. An operator with parameters is not such a name.
5. **Variables of their own are told apart by their names alone.** A variable `x` of `Abs` and the `x` of the spec are one inside an `ENABLED`, even when `Abs` gets `x <- y`.
6. A CONSTANT is always substituted, also by a variable and under a prime.

Outside `ENABLED` everything is substituted, so steps, `[A]_v` and `<<A>>_v` need no rule.

**What a table or a function of generated code may hold.** Neither knows the variables of its own. By rule 1 they only differ under a prime, so inside an `ENABLED` an expression is remembered unless it, a definition that it uses or a name in it reads such a variable under a prime (`own_in_bound_name`, `own_in_argument`). A function of generated code is refused in the same cases (`own_constant_in_recursive_operator`).

**What an operator puts under a prime.** With `G(p) == p'` the call `G(x)` reads `x` in the next state, though no prime stands there. As soon as a name stands under a prime anywhere in what an expression reaches, all that is given to any operator in it counts as read in both states (`recall.text_of`). A mark too many costs time and never an answer. An expression that uses an operator that was passed on and primes a name is not remembered, and an operator that uses itself and reaches such a prime gets no function (`prime_by_operator_remembered`, `prime_by_passed_operator`). `test/primed.py` writes random specs of this kind.

**How it is done.** `resolve.blood` puts `e` in at once. A node that stands for a variable of an instance also gets a chain of [name, instance, the same for what was put in]. `ENABLED`, `WF` and `SF` get the instance they stand in. The evaluator and `go_possible` keep that instance, the place where the mark is, and whether a name from before it is being worked out. A variable of its own has a place in the row of the successor behind the variables of the spec. A continuation remembers on which side of the mark it was made.

**What TLC takes apart in an instance.** TLC takes a property and the specification apart by their names and conjunctions, so that `[]P` becomes an invariant and `[][A]_v` a check of the steps. This matters for the exit status. Two rules change as soon as TLC is inside an instance of a module that declares a name (`live.PUT_IN`):

- An operator with arguments is not opened. What stands behind it is checked as a temporal formula: a broken `[]P` ends with 13 and not with 12, and `[][A]_v` is refused with 255. The arguments of the instance itself, as in `A(0)!P`, count too, when `A(0)!P` stands in another instance.
- A constant definition of an instantiated module that declares something has no value yet. When it is false, the property is violated by the initial state (13). Outside, the spec is "trivially false" (151).

For the same reason, what is constant only because of what was put in for a variable stays a predicate (`stays_state`). TLC does not fold it away, so it still refuses an action beside it.

### Tests

- `test/liveness.py` writes random specs with every form, and compares TLC, the definition of the formulas, the evaluator, the compiled way and the general way. The definition is worked out without a tableau or a normal form, and it also judges every trace. With `--instances` a spec has an instance of an abstract module, sometimes with another one in it. The property is often a refinement with fairness, and formulas are wrapped in a `LET`, a condition or a passed operator that does not change them.
- `test/compiled.py --properties` does the same for both searches with richer values and with errors.
- `-compare` also compares the edges of each state, every label, and each action on each edge.
- `engine.py --faults property:` plants the faults of this section, all in one program as `sequences.py` does it.
- The specs are those of `test/semantics` with a `PROPERTY`, such as `leads_to_*`, `sf_*`, `prop_*`, `const_*`, `live_*`, `step_*` and `view_*`.

### Times

Whole processes on the VM, two sessions with a load of 0.3 to 2.1. Medians, with the middle half of the runs in brackets: 25 to 60 runs of ours, and 7 of TLC, 2 for CoffeeCan1000. The VM was slower in the second session. The program of the first session still made the steps of DiningPhilosophers four times as large as needed.

| Model | First session | Times TLC | Second session | Times TLC | Budget |
|---|---:|---:|---:|---:|---:|
| CoffeeCan1000 | 68.9 ms (65.7-72.6) | 656 | 83.4 ms (76.5-85.2) | 591 | 207 |
| TokenRing | 8.9 ms (8.7-10.4) | 273 | 11.6 ms (10.2-12.3) | 239 | 51 |
| DiningPhilosophers | 5.1 ms (4.6-6.5) | 130 | 4.8 ms (4.3-5.0) | 153 | 136 |
| ReplicatedLogLive | 6.5 ms (6.1-7.8) | 137 | 8.7 ms (8.5-8.9) | 105 | 116 |

The hand-written C program for CoffeeCan1000 took 83.4 and 106.1 ms. In turn with the program of `build` before this work, one run of each: Commit 46.2 against 46.4 ms (30 pairs), CoffeeCan1000 88.1 against 93.3 (30), Philosophers7 1,886 against 1,852 (10), and 1,725 against 1,729 in the first session.

### What is different from TLC

- Which behaviour is shown. It is a real one, but TLC's choice depends on its fingerprints. So for a finite behaviour the length can differ too.
- TLC tests `[]P` as an invariant, whatever the fairness still allows. That is copied, so an answer can name a prefix that no fair behaviour has.
- When a predicate prints, TLC goes through the successors of a state in the order of their fingerprints, and here they come in the order of `Next`.
- TLC also works out the constant parts inside a definition that has nothing temporal in it. That only shows when they print.
- TLC checks properties now and then during a long search. Here that is done once at the end, as with `-lncheck final`.
- After a violated invariant or a deadlock TLC still looks whether the state that it was working on completes a finite behaviour that breaks a property. Then it prints a second report. Here only the first one is printed. The status is the same.
- `comes_again` follows only the step that stays. When a node becomes new by way of another state, or in some cases where a finite behaviour is complete in the very state of the error, TLC ends with 255 and we with 75. The same holds for an error behind more than a million states, where nobody looks.
- When a set that cannot be put in order becomes the next value of a variable, and there is fairness, TLC reports a bug of its own and ends with 75. Here it is 255.
- A passed operator with a temporal formula is refused (75) when a name in it is bound again on the way. TLC checks it.
- TLC refuses some recursive operators that take an operator (255), and fails on a `[][A]_v` whose `v` was passed on twice (255). Both are checked here.

## 15. Keys: VIEW and SYMMETRY

With a VIEW or SYMMETRY two states are the same when their **keys** are. The state itself is stored, expanded, checked and shown, and it is always the first one that was found with its key. A state outside the constraints has no key.

### What TLC does

`sym.blood` holds the permutations, and `key` in `search.blood` gives the key as one value. Both are the reference for the compiled keys. The rules are in `TLCStateMut.fingerPrint`, `Tool.getSymmetryPerms` and `MVPerms`:

- **The key of a state under SYMMETRY is its lowest image.** Images are compared variable by variable, and the first difference decides. TLC compares the values themselves. So a function with `0` for one node and `"s"` for another is an error as soon as two images of it are compared (`sym_mixed`).
- **The first variable is not the one that is declared first.** TLC goes through a Java hash table of all names that the module knows, and the order inside a chain hangs on when the table grew. `names.blood` adds the names as TLC's parser does and moves them as `Hashtable` does. `test/names.py` compares it with the parser: 2,139 specs of `test/semantics`, the 25 models and 200 generated modules with up to 1,335 names agree.
- **All products of the given maps count,** also of maps that have no inverse. Those may give a function one argument twice, which is an error (`sym_maps_to_one_functions`).
- **A VIEW is worked out on the lowest image,** not on the state (`sym_view_of_least`).
- **When the definition has as many arguments at its top as the set has members, there is no symmetry at all,** only a warning. So `Permutations({a})` and `{f, g}` do nothing (`sym_list_of_maps`). A set with fewer than two members that does not fall under this rule is refused with status 255, and so is every set that TLC does not list at once, such as `{f \in [P -> P] : ...}`.
- **The states of a trace are found again by their keys, and the constraints are left out there.** The first initial state and the first successor with the right key count. So a trace can show a state outside the constraints, and it can end with status 1 when no successor has the key (`sym_constraint_lost`).

### In the engine

`keys.blood` writes the **keyer**, one function for all entries. It runs between expand and the lookup, over the entries that have been made, and puts the key words and the hash into each. Without keys nothing of this is there, and the code is the same as before.

| Way | When | Key words |
|---|---|---|
| Compiled VIEW | a VIEW without SYMMETRY and without an effect | the value of the VIEW in a shape of its own. `code.blood` finds the shape from the description of the value and writes it as it writes a variable. Where the code would ask, a helper works the value out. |
| Tables | SYMMETRY without a VIEW, when each map has an inverse and keeps the types of model values | the lowest image of the packed state |
| Helper | both together, other maps, and a VIEW that can print. Then a step that changes nothing gets a key too, because TLC works out its VIEW again | the key of `search.blood` as a held value |

**The tables need not follow TLC's order.** The maps form a group, so two states have either all images in common or none. Any fixed way to choose one image gives the same classes. The keyer takes the lowest words.

- **Shapes are closed first.** Every list, range and length grows until it has room for the images of its own values. A function whose domain changes becomes `HELD`. So an image always has a shape, and an argument that moves finds the same shape at its new place.
- **What no permutation changes is copied once.** The rest is cut into pieces of 4 to 8 bits, laid out chunk-major (entry, target word, then map) so a loop over maps reads contiguous words. Key variables are ordered so factor-pure and small changed variables pack into the first key words without increasing `K`. Chunks whose 0 entry gives 0 for all maps share a zero row inside loops and are skipped on the single-winner path.
- **Elements of a sequence** have a table with how many of them are there, because an element that is not there has no bits and keeps none. On the single-winner path, chunks beyond the sequence length are skipped before computing their index.
- **Held values** have the list of their images under all permutations, made once for each value and found by its handle.
- **What has no table is held in the key,** though not in the state: a small set, because its members change their order, and a sequence of sequences or of large sets (`sym_seq_of_other_seqs`).
- **The word that takes the fewest loads is compared first,** and non-first words are evaluated only for maps that tie for the minimum of earlier words.
- **Values that cannot be compared.** Values in one list always can. For held values the keyer keeps one description for each group of places that values move between. When a new value does not fit in with it, that value and every new one after it ask, and the evaluator finds the error or finds that TLC never compares the two. The values that were found before can all be compared with each other, so they never ask.

#### Proof of quotient and factor canonicalization

When `sym.EXACT` holds, every map is a type-preserving bijection on `POINTS` and `sym.take_all` closes the set under composition `after(x, y)` (written `x * y`, acting on the right: `(s^x)^y = s^(x * y)`). Because `POINTS` is finite, the closed set of maps is a finite group `G`.

For any fixed list of disjoint bit-slices `(S_0, S_1, ..., S_{m-1})` that covers all moved bits of the key, let `key_min(s)` be the image `key(s^g)` that minimizes the tuple `(pi_0(s^g), ..., pi_{m-1}(s^g))` in unsigned lexicographic order over all `g in G`. Because `G` is a group, `{s^g : g in G}` depends only on the orbit `G * s` (`(s^a)^g = s^(a * g)` sweeps the same set). Therefore `key_min(s) = key_min(t)` if and only if `t = s^a` for some `a in G`.

Now partition the non-held changed leaves into `G`-orbits under `sym.generators()`. A slice `F` formed as a union of whole leaf orbits is `G`-closed: for every `g in G`, `pi_F(s^g)` depends only on `pi_F(s)` and `g`. Let `K_F = { h in G : for every leaf l in F, h fixes l's place and every value in l's shape }`. Then `pi_F(s^h) = pi_F(s)` for all states `s` and all `h in K_F`.

1. **Normality and coset invariance.** For any `g in G`, `h in K_F`, and state `s`, setting `t = s^g` gives `pi_F(s^(g * h)) = pi_F(t^h) = pi_F(t) = pi_F(s^g)`. Because `F` is `G`-closed, applying `g^-1` gives `pi_F(s^(g * h * g^-1)) = pi_F(s)`, so `K_F` is a normal subgroup of `G`, and `pi_F(s^(k_L * g * k_R)) = pi_F(s^g)` for all `k_L, k_R in K_F`.
2. **Independent factors.** Suppose we select factors `F_0, ..., F_{r-1}` with normal kernels `K_0, ..., K_{r-1}` (each `1 < |K_a| < |G|`) such that `H = K_0 cap ... cap K_{r-1}` satisfies `[G : H] = prod_{a=0}^{r-1} [G : K_a]`. Let `N_a = cap_{b != a} K_b` (with `N_0 = G` when `r = 1`). By the direct-product isomorphism `G / H ~= (G / K_0) x ... x (G / K_{r-1})`, each coset of `K_a` in `G` contains a representative `c in N_a`. Let `C_a` be one such set of `[G : K_a]` representatives. Then every `g in G` has a unique factorization `g = c_0 * c_1 * ... * c_{r-1} * h` with `c_a in C_a` and `h in H`.
3. **Exactness of staged minimization.** In `g = c_0 * ... * c_{r-1} * h`, every `c_b` (`b != a`) lies in `N_b subseteq K_a` and `h` lies in `H subseteq K_a`. By (1), `pi_{F_a}(s^g) = pi_{F_a}(s^{c_a})`, depending only on `c_a in C_a`. Therefore:
   - Minimizing `pi_{F_a}(s^{c_a})` independently over `c_a in C_a` yields the exact minimum `m_a` and winning set `W_a subseteq C_a` for every factor `a = 0..r-1`.
   - The set of all `g in G` that achieve `(m_0, ..., m_{r-1})` on `(F_0, ..., F_{r-1})` is exactly `{ c_0 * ... * c_{r-1} * h : c_a in W_a, h in H }`.
   - Minimizing the remaining (coupled or held) slices over that exact subset finds `key_min(s)`.
4. **General groups and fallback.** Nothing assumes `G` is a product of `Permutations`:
   - *Groups that are not a product* (such as `C_4`, `D_4`, or a subdirect subgroup of `S_3 x S_2`): a single proper normal kernel still gives `r = 1` with `H = K_0`, minimizing `F_0` over `C_0` and the rest over `W_0 * H`; any second kernel failing `[G : H cap K] = [G : H] * [G : K]` is kept in the trailing stage.
   - *One factor acting on two sets* (diagonal action): both sets have kernel `{e}`, so neither qualifies and the keyer falls back to the full loop (`r = 0`).
   - *Overlapping sets*: `G` is closed before kernels are computed, so overlapping generators merge into their generated group and only genuine normal kernels of `G` qualify.
   - *Variables depending on both factors*: their leaf orbits have kernel `{e}` and go to the trailing stage, evaluated over `W_0 x ... x W_{r-1} x H`.
   - Before generating code, `make_tables` verifies on the concrete group `G` that every `C_a` covers all cosets of `K_a` and that `PROD` enumerates every `g in G` exactly once; if any check fails, `NFACTORS` stays `0` and the keyer uses the full loop. `keys.lowest` compares `(TRIED[w] & mask)` in the same slice order `(F_0, ..., F_{r-1}, trailing)`.

**An entry whose key asks** is the first one that may not be looked up. The driver looks up the entries before it, and the evaluator takes over its source behind them. In a drain that source may lie before the one that is being expanded, which is then expanded again.

**A VIEW may leave a state with a value that has no end,** such as `Nat`, which TLC never lists. Then the engine gives up, and the search of `search.blood` starts from the beginning.

`-compare` also compares the key of each successor with that of `search.blood`: a VIEW in its shape, and the lowest image worked out value by value. `test/keys.py` has rules and planted faults, and gives the random specs of `compiled.py`, `sequences.py` and `sets.py` a VIEW, SYMMETRY or both.

### The four models

Whole processes on the VM (CPU 7 for ours, 4 CPUs for TLC), one session with a load of 0.1 to 1.8. Medians, with the middle half of the runs in brackets. TLC ran twice.

| Model | Ours | TLC | TLC divided by ours | Budget | States expanded, and entries checked, by the evaluator |
|---|---:|---:|---:|---:|---|
| FastPaxos | 583 ms (569-625), 21 runs | 39.2 s | 67 | 74 | 0 and 0 |
| NanoMedium | 6.81 s (6.69-6.96), 5 runs | 20.4 s | 3.0 | 100 | 22,587 and 530,586 |
| MultiPaxosSmall | 4.57 s (4.52-4.77), 5 runs | 22.0 s | 4.8 | 68 | 96,724 and 127,609 |
| CheckpointFailure | 4.83 s (4.68-4.85), 5 runs | 18.3 s | 3.8 | 87 | 48,861 and 73,874 |

**These times are from before operators that use themselves, stored sets and large actions were compiled** (section 4). In the last three the evaluator did that work. It now expands no state in any of the four, and checks one entry, for the violation in CheckpointFailure. Section 10 has their times since then.

**FastPaxos** has nothing left for the evaluator. About 70% of its time is the keyer's loop: 144 permutations for each of 320,053 successors, about 88 instructions and 12 misses of the first cache for each permutation. The tables take 500 kB. Finding the operations takes 42 ms more.

Commit, CoffeeCan1000 and Philosophers7 take as many instructions as before keys, within 0.06%. Their times in turn with the older program: 39.0 against 37.8 ms (31 pairs), 75.1 against 74.7 ms (21) and 1.73 against 1.89 s (7).

### With temporal properties

The old search does these alone, because each step has to be looked at by itself.

- An edge leads to a key, and the state stored for it may be another one than the successor. So each edge leads to a **point**, which is the values that the step really gave. `live.end_edges` makes the points of a state when it has been expanded, and keeps which actions each step was one of.
- TLC works predicates out on the point, and actions on the stored state and the point. When a node of the tableau is found for a state that has been expanded before, TLC expands the point instead of the stored state (`live.expand`, `successors_of`).
- A step inside one node counts: another state with the same key is a step of the action. Whether a node can repeat itself TLC decides by the first such step alone.
- TLC writes its warning about SYMMETRY and then goes on. The behaviour that it shows is made of real steps, but it closes only under the key. It can keep every property, and then the message names none (`view_hides_7`).

For compiled code, the entries of each state would have to be made a second time after the search and kept as points. No model of the 25 needs that: ReplicatedLogLive has 37 states.

## 16. The CommunityModules

**The files are in the program as they are.** `build.sh` puts the folder `modules` behind the function `blood_tla_modules` (`tools/modules.S`), and `mem.built_in_file` finds one of them. Nothing of it is read before a specification needs a module that no folder has. The text must not be changed or shortened: TLC orders strings by when it first met them, and the words of a module count.

**What TLC has in Java is in `overrides.blood`,** by module, operator and number of arguments, wherever the module was found. The operators are worked out by `community.blood`. TLC's parser looks at the definition as it is written, so `resolve.put_java_in` changes the body only after the levels have been checked. After that everything sees an ordinary definition whose body is a built-in operator from 100 on. `infer.blood` knows nothing about those, and generated code leaves them to the evaluator.

The Java code and the definition of an operator are not the same:

| Operator | What Java does |
|---|---|
| all | works out every argument first, also one that the definition never looks at |
| `FoldSet`, `FoldFunction`, `FoldFunctionOnSet`, `FoldSeq` | begins with the first member, where the definition ends with it |
| `AntiFunction` | takes the first argument for each value |
| `IsPrefix`, `ReplaceFirstSubSeq`, `ReplaceAllSubSeqs`, `LongestCommonPrefix` | also take strings |
| `factorial` | is a function in the module, so TLC does not put its Java operator in |
| `choose` | takes the result from a table, at a place that it works out with 32 bits. For a large first argument it fails (75) |

These end with "unsupported", although TLC gives an answer:

- `FoldBag` when the order of the members can matter. Java goes through a bag in the order in which it was written, and a value here does not tell that. Up to 10 members every order is tried, and `+` and `*` need no test.
- `CausalOrder`, whose order depends on the fingerprints of the values and so on the number after `-fp`, which TLC draws.
- `kSubset` of an endless set, and every set of more than 1,000,000 members that one of these operators would have to list.
- What needs a file, a program, a picture or real numbers.

**A parameter that is called like a variable** counts as that variable when TLC decides what it can work out before the search (`getLevelBoundAppl`), because it goes by the name. That can only be a parameter of another module, as in `BagAdd(B, x)` in a specification with the variable `x`. `resolve.reads_like_variable` does the same.

## 17. What other programs read

**`-tool`** is one function: `mem.message(code, level)` begins a message. Without `-tool` it writes "Error: " or "Warning: " or nothing. A message ends when the next one begins, before the specification prints something (`eval.print`), and with the program. What is taken back from the output takes the message with it: `mem.end_message` writes nothing when the output is shorter than where the message began. So a new report needs only its code from TLC's `EC.java`.

**`-dump dot,actionlabels`** always takes the search by the evaluator, because generated code does not know which part of the next-state action made a step. `eval.run_parts` goes through the parts in the same order as `eval.run`, and it is what prints the names in a trace. The file is written while states are found. `mem.put_aside` moves text from the output to the file. TLC names a state by its fingerprint and this program by its number.

**The variables of a state** are printed in TLC's order, which `names.order` works out, everywhere.

**`TLCGet("distinct")`** is the number of states in the store, so it needs the search by the evaluator too. `search.asks_tlc` looks whether the specification can come to it. An unused definition with a `TLCGet` does not matter, and while the engine runs `search.distinct` has no number, so a gap in that rule would end with "unsupported" and not with a wrong number.

**The statechart skill** calls the program as `JAVA=blood-tla TLA2TOOLS=x`. `sany.blood` writes the part of SANY's XML that has names and levels. For 45 specs `chart.mmd` and `report.md` are the same as with Java TLC.

### What is different from TLC

- After an error in an assumption or an initial state TLC leaves its graph file unfinished. This program finishes it. After an evaluation error TLC makes the step again, and writes its lines a second time. When a finite behaviour breaks a property, TLC stops as soon as it has it, and the file here has the steps up to the end of the search.
- With `-tool` the time is UTC. The lines "Parsing file" have no path. The message of a successful run does not say how close the fingerprints came to each other, because there are none.
- After an evaluation error there is no message with the nested expressions (2103), and an error that TLC wraps twice is one message.

## 18. The level check of TLC's parser

TLC refuses a spec whose levels do not fit: 0 constant, 1 state, 2 action, 3 temporal. `levels.blood` follows the code of its parser (`tla2sany.semantic`, revision 7c00e6c), method by method. Before that, the check here was derived from examples, and each new one broke another: of 2,000 random modules, 34 were accepted that TLC refuses, and 32 the other way round.

- **Every module is checked by itself**, before anything is put in. `resolve.alone` resolves it once more for that, without the config. So no body is looked at again with other things in it.
- **For each expression** there is its level, the names it depends on, the highest level that each name may have, and the same for the arguments of operators that are parameters.
- **An instance translates these through its WITH** (`put_in`, SANY's `Subst`). `K!S` has the data of `S`. A limit on a name of the module goes to everything that the expression in the WITH depends on, whatever that expression looks like. In a module with a level of its own, a `CONSTANT` that is an argument of anything may be a constant only, and a `VARIABLE` a state.
- **Only what is an argument of something is limited.** `S == c` limits nothing, `S == c + 1` does.
- **Operators of one RECURSIVE section** share the highest level among them, also with those between them that do not use themselves.
- **A `LAMBDA` is looked at once.** SANY never marks it as part of a RECURSIVE section, so the second look at the section keeps the level that the first one found, which may be too low (`level_recursive_lambda_temporal`).
- **A module has what its context has.** `LOCAL` definitions of a module that it extends are looked at, but they are no part of it. An instance has no `LOCAL` definition either. A module inside another one is found from where it can be seen, because two modules may each have one with the same name.
- **The RECURSIVE sections of an inner module are looked at twice**, once for the module around it. The second time SANY knows the levels of the `RECURSIVE` operators in a `LET`, so it refuses more there than in a module of its own.
- **SANY forgets in places which names stand below a prime or `ENABLED`:** in a `LET`, after a label, and for an operator that is an argument. That matters where an operator is put in for a constant one.
- **The definitions in TLC's own modules count**, not what the operators do. In `Naturals`, `a*b` is `TRUE`, so the level of a product is 0. `resolve.ignored` lists such arguments.

`K!S` and `S` are matched by their place in the source, and by the places of the instances between them. `resolve.level` is another function: it says what an expression is with everything put in, and the search uses it.

An operator that takes an operator may not be an argument, but a WITH may put one in for `F(_)`. Then its parameter gets a value, and TLC takes that value for every call of the parameter, so `resolve.as_operator` makes a `LAMBDA` of it. An instance with parameters passes the operator on as a `LAMBDA` itself, and `as_meaning` marks that one in the same way.

**Not the same as in SANY:** it accepts a second instance of the same name when both have the same definitions, as in `Z == INSTANCE M WITH c <- 1` and `LET Z == INSTANCE M WITH c <- 2 IN Z!Op`, with a warning. This program refuses that as a name that is defined twice.

`test/levels.py` compares this with TLC's parser, and `--faults` plants mistakes in it. The specs `inst_limit_*` and `level_*` in `test/semantics` hold single cases.

## 19. Opened instances

`I(p) == INSTANCE M WITH c <- e` makes a definition `c` with the parameter `p` and the body `e`, and every use of `c` in `M` calls it with the `p` around it. So **names alone are enough**: a body is right when each parameter of the instances around it is bound. Working out `e` at each use is right too, only slow, and TLC prints less often. So the evaluator keeps the value for as long as the instance is open. `enter_inst` binds the parameters, then one `H_SUB` for each WITH expression, which keeps its value, and then `H_INST`, the mark that this instance is open.

The rule: **a missing mark costs time and never an answer.** Compiled code makes environments of its own, without marks. Nobody has to add them.

- `names_for` in `eval.blood` gives every body of a definition its names, and `open_operator` those of an operator that was passed on. Nothing else opens an instance.
- **Parameters come from arguments in one case only**, which `own_instance` decides: the definition has all parameters of the instance as its own first ones, and the call gives that many arguments. A definition of a `LET` inside an instance has none of them. It finds them among the names that the `LET` stands in.
- **A kept value counts only while its names mean the same.** `nearest` finds a mark or a kept value, and gives up when it meets a nearer binding of one of the parameters, or another round of the same `LET`. Then the expression is worked out again.
- An instance that is open already is used again only for a call that passes its parameters on.

The `@` of the caller comes before the instance is opened, because a WITH in a `LET` may have an `@` too. A definition without parameters of an instance in a `LET` is worked out in the open instance when the call stands in it or in one inside it (`still_open`), and in the `LET` otherwise. There it opens the instance for itself, as in TLC, but only in a spec with a `Print` (`let_env`), because nothing else shows it.

With `c <- c` the inner instance gets the definition that the outer one put in. It belongs to the outer one only, which keeps its value.

Four mistakes came from the opposite rule, that every environment has to hold the marks: `LET` with parameters, the parameters in a trace, `UNCHANGED`, and the names from compiled code, where the arguments of a `LET` operator were read past their end.

A `Print` in a WITH expression writes once for each opening, as in TLC. A constant one that writes nothing is worked out once for the whole run.

**Not the same as in TLC:** the lines that constant definitions of an instance print before the search. TLC works these definitions out in an order of its own, and some of them more than once. The values are the same.

`test/opened.py` builds the program with `CHECKED` on. That build looks at every body for the parameters of its instance, and works out every kept WITH value a second time without any mark, which is what version 0.1.0 did. When something differs it ends with status 99.

### How a function was made

A value here does not show how it was made. TLC goes by that in two places:

- **EXCEPT with a model value that has no type as the argument.** TLC refuses it for a record, for a tuple and for a function on `a..b`, and leaves every other function as it is. `resolve.makes` looks at which of these can be made by what the config names or an assumption uses. Where it makes both kinds, the program says "unsupported" and ends with 75.
- **A function on an empty range**, such as `[i \in 1..0 |-> i]`, takes numbers only. That is what `<<>>` does, so it is `EMPTY_TUP` here. The one on `{}` is `EMPTY_FCN`.

**Not the same as in TLC:** what is printed for a range that TLC still has as one. `PrintT(DOMAIN [i \in 0..1 |-> i])` writes `{0, 1}`, where TLC writes `0..1`. Each function would have to remember its domain as it was written, and two equal functions would then be two values.

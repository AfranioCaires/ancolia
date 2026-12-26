"""Which sequences become ligatures, and what draws each one."""

ARROWS = """
    -> --> ---> <- <-- <--- <-> <--> <---> => ==> ===> <== <=== <=> <==> <===> ->> -->> <<- <<--
    =>> |-> |--> <-| <--| |=> |==> <=| <==| ~> ~~> <~ <~~ <~>
"""

EQUALITIES = {"==": 2, "===": 3, "!=": 2, "!==": 3, "=/=": 2}
"""Number of bars of each sign; with `!` or `/` they are struck through."""

INEQUALITIES = {"<=": "lessequal", ">=": "greaterequal", "=<": "lessequal"}
TRIANGLES = ["|>", "||>", "|||>", "<|", "<||", "<|||"]

RESPACED = """
    <|> <||> <$> <$ $> <*> <* *> <+> <+ +> <&> <> <=< >=> =<< >>= <<= >>>= << >> <<< >>> := ::=
    =:= =: :: ::: ::< :> <: :? :?> += -= *= /= %= &= |= ^= ~= ?= ??= ||= &&= **= //= .= =~ !~ ~~
    ~~~ ~- -~ -- ++ ** *** ?. ?? ??? ?: !! !!! !. .. ... ..= ..< ;; ;;; && &&& || ||| $$ %% ^^ @@
    ,, // /// /* */ /** **/ </ /> </> <!-- <! <? ?> {- -} \\\\ \\/ /\\ #! #? #: #= #_ #( #{ #[ [| |]
    {| |} www
"""

RAILS = {
    "##": "numbersign",
    "###": "numbersign",
    "####": "numbersign",
    "+++": "plus",
    "---": "hyphen",
}
"""Repetitions whose horizontal bars join."""

OPTIONAL = {
    "ss03": {
        "arrows": [">-", "-<", ">>-", "-<<", ">->", "<-<", "|-", "-|", "||-", "|=", "=|"],
        "unequal": ["/="],
    },
    "ss04": {"unequal": ["~="]},
    "ss05": {"unequal": ["<>"], "respaced": ["(*", "*)"]},
}
"""Sequences whose meaning depends on the language, so they are off by default."""

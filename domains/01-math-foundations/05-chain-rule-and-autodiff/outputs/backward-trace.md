# Reference forward and backward trace

For [lesson 01.05](../README.md), start with $x=2$, $y=3$, $m=xy$, $s=m+x$, and
$L=s\cdot s$. The forward pass and accumulated derivatives are:

| Node | Value | Derivative of $L$ with respect to the node | Where the derivative comes from |
| --- | ---: | ---: | --- |
| $L$ | 64 | 1 | Seed the scalar output. |
| $s$ | 8 | 16 | Two operand edges contribute 8 each. |
| $m$ | 6 | 16 | The addition passes through the derivative of $s$. |
| $x$ | 2 | 64 | The addition contributes 16 and the product contributes $16\cdot3=48$. |
| $y$ | 3 | 32 | The product contributes $16\cdot2=32$. |

The numerical check of $[x(y+1)]^2$ gives the same gradient to six decimal places.
Run from the repository root:

```shell
uv run --locked python domains/01-math-foundations/05-chain-rule-and-autodiff/code/autodiff.py
```

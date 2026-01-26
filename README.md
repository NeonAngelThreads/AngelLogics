# AngelLogics

AngelLogics is an advanced general logic expression builder and generator, supporting to serialize boolean expressions 
by using the logic notations.

## Why AngelLogics

- **Easy to use**, AngelLogics aggregated miscellaneous built-in functions logic metrics that aimed to software testing, such as widely used `CNF expressions`, and 
`Linked expressions`.

## Features:
**Implemented APIs:**
- [`Linked Expression`]()
- [`CNF Expression (Beta version)`]()
- [`Logic Conditions`]()
- [`Atomic Variables`]()

**Flatten Model:**
- [`Model Manager`]()
- [`Mutation Generator`]()

# Getting Started:
1. Build a simple expression via several atomic variables. An example was shown below: 
```python
from src.angel_logics.core import AtomicVariable
from src.angel_logics.core.expressions import CNFExpressionBuilder, ExpressionSerializer

# -- To create several variables a, b, c and d
# -- where negation is meaning the inverter.
a = AtomicVariable("a", negation=False)
b = AtomicVariable("b", negation=False)
c = AtomicVariable("c", negation=False)
d = AtomicVariable("d", negation=False)  # negation = False means neg

expr = CNFExpressionBuilder.of("a AND -(b AND -c)") # build an expression
print(ExpressionSerializer.deserialize(expr)) # deserialization test.

```
Output:
```pycon
>>> (a AND -(b AND -c))
```

2. Evaluate above expression. 
The code shown above solely defines a boolean function. our goal is to evaluate the function with some inputs.  
Here is an example:
```python
# we simply call expr.evaluate() function.
_input = [a, b, c] # to define an input of the function.
bo = expr.evaluate(_input) # [a, b, c] means that a=1, b=1 and c=1

print(bo)
```
Output:
```pycon
>>> False
```

3. **CNF Expression Builder (Beta):**
Another expression metrics is CNF.
```python
be = CNFExpressionBuilder() # AngelLogic API
be.append("1 4 -2 -5 2") # each digit is recognized as a variable. where "-" meaning the inverters.
be.append("0 1 -2 7")

print(be.build())

```
Output:
```pycon
>>> ((1 OR 4 OR -2 OR -5 OR 2) AND (0 OR 1 OR -2 OR 7))
```

# Community
Encountered a bug? issues and suggestions are welcome.  
My Bilibili space:
https://m.bilibili.com/space/386644641  

**Made with ❤️ by NeonAngelThreads**
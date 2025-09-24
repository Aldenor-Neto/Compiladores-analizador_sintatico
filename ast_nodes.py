from dataclasses import dataclass
from typing import List, Optional, Any

@dataclass
class Program:
    body: List[Any]

@dataclass
class Let:
    lhs: Any
    init: Any
    line: int
    col: int

@dataclass
class Assign:
    target: Any
    value: Any
    line: int
    col: int

@dataclass
class If:
    test: Any
    then: Any
    otherwise: Optional[Any]
    line: int
    col: int

@dataclass
class While:
    test: Any
    body: Any
    line: int
    col: int

@dataclass
class Return:
    value: Optional[Any]
    line: int
    col: int

@dataclass
class Block:
    body: List[Any]
    line: int
    col: int

@dataclass
class Call:
    callee: Any
    args: List[Any]
    line: int
    col: int

@dataclass
class Index:
    target: Any
    index: Any
    line: int
    col: int

@dataclass
class BinOp:
    op: str
    left: Any
    right: Any
    line: int
    col: int

@dataclass
class Var:
    name: str
    line: int
    col: int

@dataclass
class Num:
    value: str
    line: int
    col: int

@dataclass
class Bool:
    value: bool
    line: int
    col: int

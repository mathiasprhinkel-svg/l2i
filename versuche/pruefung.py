"""Nur ein begrenzter Ausdruck. Keine Ausführung von Modellcode durch Python."""
import ast
import keyword
import operator as op
import re
import unicodedata as ud
from collections import Counter

FASSUNGEN = ('EN', 'DE', 'DE-ASCII', 'MIX', 'ABBR')
ASCII = str.maketrans(dict(zip('äöüßÄÖÜẞ', ['ae','oe','ue','ss','Ae','Oe','Ue','SS'])))
FN = {f.__name__: f for f in (len, min, max, sum, sorted, abs, round)}
METHODEN = {str: {'strip','lower','casefold','count','split','replace','startswith','endswith'},
            list: {'count'}, tuple: {'count'}, dict: {'get'}}
OPS = {ast.Add:op.add, ast.Sub:op.sub, ast.Mult:op.mul, ast.Div:op.truediv,
       ast.FloorDiv:op.floordiv, ast.Mod:op.mod, ast.Eq:op.eq, ast.NotEq:op.ne,
       ast.Lt:op.lt, ast.LtE:op.le, ast.Gt:op.gt, ast.GtE:op.ge,
       ast.In:lambda a,b:a in b, ast.NotIn:lambda a,b:a not in b,
       ast.Is:op.is_, ast.IsNot:op.is_not, ast.Not:op.not_, ast.USub:op.neg, ast.UAdd:op.pos}

def namen(f, variante):
    raw = [dict(zip(('EN','DE','MIX','ABBR'), t), **{'DE-ASCII':t[1].translate(ASCII)})[variante]
           for t in f[2]]
    norm = [ud.normalize('NFKC', s) for s in raw]
    result = [s + '_' + str(norm[:i].count(norm[i])+1) if norm.count(norm[i]) > 1 else s
              for i,s in enumerate(raw)]
    if (len(set(map(lambda s: ud.normalize('NFKC',s),result))) != len(result)
        or any(not s.isidentifier() or keyword.iskeyword(s) or s in FN for s in result)
        or variante == 'DE-ASCII' and not all(s.isascii() for s in result)):
        raise ValueError(result)
    def paare(seq):
        return sum(n*(n-1)//2 for n in Counter(seq).values())
    return result, [paare(raw), paare(norm), paare(ud.normalize('NFC',s) for s in raw),
                    paare(s.casefold() for s in raw), paare(s.translate(ASCII) for s in raw)]

def kopf(ns):
    return 'def solve(' + ', '.join(ns) + '):'

def prompt(f, sprache, variante):
    return f[{'DE':0,'EN':1}[sprache]] + '\n' + kopf(namen(f,variante)[0]) + '\n    return ...'

SYSTEM = ('Continue the supplied Python return statement with only the missing expression. '
          'Do not repeat the function signature or return keyword. No Markdown or explanation. '
          'Parameters in order of description. Use arithmetic without powers, comparisons, '
          'boolean or conditional expressions, indexing, slicing, lists, tuples, len, min, max, '
          'sum, sorted, abs, round, strip, lower, casefold, count, split, replace, get, startswith, endswith. '
          'No imports, assignments, loops or comprehensions.')

def praefix(frage):
    head,sep,tail=frage.rpartition('\n    return ...')
    if not sep or tail or not head.splitlines()[-1].startswith('def solve('):
        raise ValueError('Gerüst')
    return head.splitlines()[-1]+'\n    return'

def vervollstaendige(frage,text):
    return praefix(frage)+' '+text.strip()

def ersetze(expr, mapping):
    tree = ast.parse(expr,mode='eval')
    for n in ast.walk(tree):
        if isinstance(n,ast.Name):
            n.id = mapping.get(n.id,n.id)
    return ast.unparse(tree)

def referenz(f,v):
    ns = namen(f,v)[0]
    m = dict(zip('abcdefghijklmnopqrstuvwxyz',ns))
    expr = ersetze(f[3],m)
    if ersetze(expr,{v:k for k,v in m.items()}) != ersetze(f[3],{}):
        raise ValueError(expr)
    return ud.normalize('NFC',kopf(ns)+'\n    return '+expr+'\n')

def klein(x):
    if type(x) is int and x.bit_length()>128 or type(x) is float and not abs(x)<=1e100:
        raise ValueError('Zahl')
    if type(x) in (str,tuple,list,dict) and len(x)>1024:
        raise ValueError('Länge')
    return x

def wert(node,env):
    def w(n):
        return klein(wert(n,env))
    if isinstance(node,ast.Constant) and type(node.value) in (int,float,str,bool,type(None)):
        return node.value
    if isinstance(node,ast.Name):
        return env[node.id]
    if isinstance(node,ast.UnaryOp):
        return OPS[type(node.op)](w(node.operand))
    if isinstance(node,ast.BinOp):
        a,b = w(node.left),w(node.right)
        if isinstance(node.op,ast.Mod) and isinstance(a,str):
            raise ValueError('Format')
        if isinstance(node.op,ast.Mult) and (isinstance(a,(str,list,tuple)) or isinstance(b,(str,list,tuple))):
            if type(b) is not int or len(a)*abs(b)>1024 or type(a) is not str:
                raise ValueError('Wiederholung')
        return OPS[type(node.op)](a,b)
    if isinstance(node,ast.Compare):
        a=w(node.left)
        for o,t in zip(node.ops,node.comparators):
            b=w(t)
            if not OPS[type(o)](a,b):
                return False
            a=b
        return True
    if isinstance(node,ast.IfExp):
        return w(node.body if w(node.test) else node.orelse)
    if isinstance(node,ast.BoolOp):
        for t in node.values:
            x=w(t)
            if bool(x)==isinstance(node.op,ast.Or):
                break
        return x
    if isinstance(node,ast.Subscript):
        return w(node.value)[w(node.slice)]
    if isinstance(node,ast.Slice):
        return slice(*(w(n) if n else None for n in (node.lower,node.upper,node.step)))
    if isinstance(node,(ast.Tuple,ast.List)):
        return (list if isinstance(node,ast.List) else tuple)(map(w,node.elts))
    if isinstance(node,ast.Call) and not node.keywords:
        args=list(map(w,node.args))
        if isinstance(node.func,ast.Name):
            return FN[node.func.id](*args)
        if isinstance(node.func,ast.Attribute):
            x=w(node.func.value)
            if node.func.attr in METHODEN.get(type(x),()):
                return getattr(x,node.func.attr)(*args)
    raise ValueError(type(node).__name__)

def gleich(a,b):
    if type(a) in (int,float) and type(b) in (int,float):
        return a==b
    if type(a) is not type(b):
        return False
    if type(a) in (list,tuple):
        return len(a)==len(b) and all(gleich(x,y) for x,y in zip(a,b))
    return a==b

def pruefe(text,f,v):
    if len(text)>8192:
        return 'Länge'
    m=re.fullmatch(r'\x60{3}(?:python|py)?\s*\n(.*?)\n\x60{3}',text.strip(),re.S)
    code=(m[1] if m else text).strip()
    ns=namen(f,v)[0]
    if '\x60\x60\x60' in code or not code.startswith(kopf(ns)):
        return 'Format'
    try:
        tree=ast.parse(code)
        if len(tree.body)!=1 or len(tree.body[0].body)!=1 or sum(1 for _ in ast.walk(tree))>160:
            return 'Form'
        r=tree.body[0].body[0]
        if not isinstance(r,ast.Return):
            return 'Form'
        for args,y in f[4]:
            if not gleich(klein(wert(r.value,dict(zip(ns,args,strict=True)))),y):
                return 'Test'
        return 'OK'
    except Exception as e:
        return type(e).__name__

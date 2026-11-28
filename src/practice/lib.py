"""Helpers for writing IELTS practice content compactly."""
L = "ABCDEFGHIJKLMNOP"

def gap(q, ans, expl, bn):
    """Typed answer. q may contain ___ where the box goes. ans: str or list of accepted strings."""
    return dict(kind="gap", q=q, ans=[ans] if isinstance(ans, str) else list(ans), expl=expl, bn=bn)

def mcq(q, opts, ans, expl, bn):
    return dict(kind="mcq", q=q, opts=[[L[i], o] for i, o in enumerate(opts)], ans=[ans], expl=expl, bn=bn)

def multi2(q, opts, ans, expl, bn):
    """'Choose TWO letters' item: worth 2 marks."""
    return dict(kind="multi2", q=q, opts=[[L[i], o] for i, o in enumerate(opts)], ans=list(ans), expl=expl, bn=bn)

def tf(q, ans, expl, bn):
    assert ans in ("TRUE", "FALSE", "NOT GIVEN")
    return dict(kind="tfng", q=q, ans=[ans], expl=expl, bn=bn)

def yn(q, ans, expl, bn):
    assert ans in ("YES", "NO", "NOT GIVEN")
    return dict(kind="ynng", q=q, ans=[ans], expl=expl, bn=bn)

def m(q, ans, expl, bn):
    """Matching: answer is one key from the group's options list."""
    return dict(kind="match", q=q, ans=[ans], expl=expl, bn=bn)

def group(instr, items, options=None):
    g = dict(instr=instr, items=items)
    if options:
        g["options"] = [list(o) for o in options]
    return g

def lpart(title, context, speakers, script, groups):
    """Listening part. speakers: {name: 'm'|'f'}; script: [(speaker, text), ...]."""
    return dict(title=title, context=context, speakers=speakers, script=[list(x) for x in script], groups=groups)

def rpart(title, paras, groups, sub=None):
    """Reading passage. paras: [(label or '', text), ...]."""
    return dict(passage=dict(title=title, sub=sub, paras=[list(p) for p in paras]), groups=groups)

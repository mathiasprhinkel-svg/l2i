"""Darstellung und Rückweg. Erst nach Sperre des geprüften Korpus verwenden."""
import hashlib
import lzma
from pathlib import Path
from tempfile import TemporaryDirectory
from pruefung import FASSUNGEN, namen, referenz
from vorlauf import post

def quellen(familien):
    for v in FASSUNGEN:
        teile=[]
        for k,f in sorted(familien.items()):
            code=referenz(f,v)
            teile.append(code)
            yield k,v,code
        yield 'gesamt',v,'\n'.join(teile)

def tokenzahl(port,text):
    ids=post(port,'tokenize',dict(content=text,add_special=False,parse_special=False))['tokens']
    if post(port,'detokenize',dict(tokens=ids))['content']!=text:
        raise ValueError('Tokenizer-Rückweg')
    return len(ids)

def tokenzeilen(port,familien):
    for k,v,code in quellen(familien):
        if k=='gesamt':
            continue
        yield k,v,tokenzahl(port,code),sum(tokenzahl(port,s) for s in namen(familien[k],v)[0])

def packen(code):
    import zstandard as zstd
    from zenith.udisco.uds7 import pack_files, UDS7Reader
    raw=code.encode()
    with TemporaryDirectory(prefix='l2i-') as tmp:
        path=Path(tmp)/'code.uds7'
        pack_files({'code.py':raw},path,compression='mod',parallel=False)
        with UDS7Reader(path) as reader:
            back=reader.read_file('code.py',max_workers=1)
        u=path.read_bytes()
    z=zstd.ZstdCompressor(level=3,threads=0).compress(raw)
    x=lzma.compress(raw,format=lzma.FORMAT_XZ,preset=6)
    for name,packed,decoded in [('uds7-mod',u,back),('zstd-3',z,zstd.ZstdDecompressor().decompress(z)),
                                 ('xz-6',x,lzma.decompress(x))]:
        if decoded!=raw:
            raise ValueError(name)
        yield (name,len(code),len(raw),len(packed),len(packed)/len(raw),
               *(hashlib.sha256(data).hexdigest() for data in (raw,packed,decoded)))

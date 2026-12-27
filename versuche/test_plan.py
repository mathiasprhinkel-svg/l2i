import io
import unittest
from contextlib import redirect_stdout
from dauer import dauer
from matrix import MODELLE, ZIEL, plan
from kalibrierung import KAL
from pruefung import FASSUNGEN, namen, pruefe, referenz
from vorlauf import eintraege

class Messplan(unittest.TestCase):
    def test_praefix(self):
        from reihe import vorlauf_pruefen
        from pruefung import vervollstaendige,prompt
        for f in KAL.values():
            for v in FASSUNGEN:
                q=prompt(f,'DE',v)
                ref=referenz(f,v)
                self.assertEqual(pruefe(vervollstaendige(q,ref.split('return ')[1]),f,v),'OK')
                self.assertNotEqual(pruefe(vervollstaendige(q,ref),f,v),'OK')
        rows=[dict(modell=m,status='OK',plan='1.3') for m in MODELLE for _ in KAL]
        vorlauf_pruefen(rows)
        rows[0]['plan']='1.2'
        with self.assertRaises(ValueError):
            vorlauf_pruefen(rows)
        rows[0]['plan']='1.3'
        rows[0]['status']=rows[1]['status']='Format'
        with self.assertRaises(ValueError):
            vorlauf_pruefen(rows)

    def test_stream(self):
        from unittest.mock import patch
        from vorlauf import generiere
        import json
        class Antwort(list):
            status=200
        def chunk(**kwargs):
            return b'data: '+json.dumps(kwargs).encode()
        with patch('vorlauf.eingabe',return_value=[1,2]),patch('vorlauf.http.client.HTTPConnection') as conn:
            response=Antwort([chunk(content='def '),chunk(content='solve')])
            conn.return_value.getresponse.return_value=response
            with self.assertRaises(RuntimeError):
                generiere(1,'probe')
            response.append(chunk(stop=True,tokens_evaluated=2,tokens_predicted=2,
                                  timings=dict(prompt_ms=1,predicted_ms=2,cache_n=0)))
            self.assertEqual(generiere(1,'probe')[:3],('def solve',2,2))
            response[-1]=chunk(stop=True,tokens_evaluated=2,timings=dict(cache_n=1))
            with self.assertRaises(ValueError):
                generiere(1,'probe')

    def test_zeitfolgen(self):
        from reihe import folgen
        for m in MODELLE:
            parts=list(folgen(m))
            self.assertEqual(len(parts),1920)
            for name in ('zeit1','zeit2','zeit3'):
                self.assertEqual(sorted(row[1:] for row in parts if row[0]==name),
                                 [row[1:] for row in parts if row[0]=='erst'])

    def test_korpus(self):
        from korpus import validiere
        from familien import FAMILIEN
        from pruefung import gleich
        self.assertTrue(gleich(1.0,1))
        self.assertFalse(gleich(True,1))
        self.assertFalse(gleich(0,False))
        rows=list(validiere(FAMILIEN))
        self.assertEqual(len(rows),270)
        self.assertEqual([(k,v) for k,v,_,counts in rows if counts[1]],[('F05','DE-ASCII')])

    def test_paarung(self):
        from auswertung import effekte
        from matrix import matrix
        rows=[dict(modell=m,familie=k,aufgabe=s,namen=v,erfolg=str(int(v=='DE')),
                   lauf='erst',uuid='test') for m,_,_,k,_,_,s,v in matrix()]
        result=list(effekte(rows))
        self.assertEqual(len(result),5)
        for m,d,count in result:
            self.assertEqual(d,[1]*48)
            self.assertEqual(count,[(48,0,0)]*2)
        for bad in [rows[:-1],rows+[rows[0]]]:
            with self.assertRaises(ValueError):
                list(effekte(bad))

    def test_plan(self):
        self.assertEqual(ZIEL.read_bytes().replace(b'\r\n',b'\n'),plan())
        self.assertEqual(len(plan().splitlines()),2401)
        self.assertEqual(len(list(eintraege())),6)

    def test_beispiele(self):
        for f in KAL.values():
            for v in FASSUNGEN:
                code=referenz(f,v)
                self.assertEqual(pruefe(code,f,v),'OK')
                self.assertNotEqual(pruefe(code.split('return')[0]+'return None',f,v),'OK')
        f=KAL['K2']
        self.assertEqual(pruefe(referenz(f,'EN').replace('+ 4','+ 5'),f,'EN'),'Test')

    def test_grenzen(self):
        f=KAL['K5']
        prefix=referenz(f,'DE').split('return')[0]+'return '
        for s in ["open('a')","(1).__class__","2**65536","'a'*1000000","[1]*10000000",
                  "1\nimport os","__import__('os')","1; pass","abs(1)","1\n"+referenz(f,'DE')]:
            self.assertNotEqual(pruefe(prefix+s,f,'DE'),'OK')

    def test_kollision(self):
        f=(None,None,[('d','maße','d','d'),('m','masse','m','m')])
        ns,k=namen(f,'DE-ASCII')
        self.assertEqual(ns,['masse_1','masse_2'])
        self.assertEqual(k[0:2],[1,1])

    def test_zeit(self):
        rows=[dict(modell=m,id=k,uuid='test',sha256=m,sekunden='5',status='OK')
              for m in MODELLE for k in KAL]
        with redirect_stdout(io.StringIO()):
            self.assertEqual(dauer(rows),48000)
            with self.assertRaises(ValueError):
                dauer(rows[:-1])
            rows[0]['uuid']='wechsel'
            with self.assertRaises(ValueError):
                dauer(rows)

if __name__=='__main__':
    unittest.main()

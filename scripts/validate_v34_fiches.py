"""V34, V35 et V37 : fiches complétées, en trois rubriques (stdlib only)."""
import json
from validate_v10_assets import ROOT
from fuller_catalog_v34 import TEXTS as V34
from fuller_catalog_v35 import TEXTS as V35
from fuller_catalog_v37 import MUSCLES, TEXTS as V37
if __name__=='__main__':
    parts={p['id']:p for p in json.loads((ROOT/'data/catalog.json').read_text())}
    full=[p for p in parts.values() if p.get('mechanism')]
    assert len(full)==len(parts)==972,(len(full),[p['id'] for p in parts.values() if not p.get('mechanism')])
    assert not set(V34)&set(V35) and not (set(V34)|set(V35))&(set(V37)|set(MUSCLES))
    for p in full:
        assert p['facts'] and 'clinical' in p,p['id']
        for field in ('mechanism','facts','clinical'):
            text=p[field]
            # A VR page shows one section: it must stay short and be a full sentence.
            assert len(text)<=290 and '\n' not in text and (not text or text.endswith(('.','!'))),(p['id'],field,len(text))
            assert not any(c in text for c in '—→[]'),(p['id'],field)
    for p in parts.values():
        twin=parts.get(p['id'][:-6]+'_gauche') if p['id'].endswith('_droit') else None
        if twin: assert bool(p.get('mechanism'))==bool(twin.get('mechanism')),p['id']
    print('V34_FICHES_OK',len(V34)+len(V35)+len(V37)+len(MUSCLES),'textes,',len(full),'fiches')

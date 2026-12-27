"""V34 : fiches complétées des organes ajoutés depuis la V22 (stdlib only)."""
import json
from validate_v10_assets import ROOT
from fuller_catalog_v34 import TEXTS
if __name__=='__main__':
    parts={p['id']:p for p in json.loads((ROOT/'data/catalog.json').read_text())}
    full=[p for p in parts.values() if p.get('mechanism')]
    assert len(TEXTS)==113 and len(full)==162,(len(TEXTS),len(full))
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
    print('V34_FICHES_OK',len(TEXTS),'organes,',len(full),'fiches')

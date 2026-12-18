"""Dump corpus slices (essays / editions) to plain-text files for reading.
Usage: python3 book/tools/extract.py OUTDIR"""
import json,sys,os,importlib.util,re
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,root)
s=importlib.util.spec_from_file_location('g',os.path.join(root,'generate_site.py'))
g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
posts=json.load(open(os.path.join(root,'data/all_posts.json')))
out=sys.argv[1];os.makedirs(out,exist_ok=True)
posts.sort(key=lambda x:x['published_at'])
def dump(name,L):
    with open(os.path.join(out,name),'w') as f:
        for x in L:
            tags=','.join(t['slug'] for t in x['tags'] if not t['slug'].startswith('hash-'))
            f.write(f"\n\n=====\nSLUG: {x['slug']}\nTITLE: {x['title']}\nDATE: {x['published_at'][:10]}\nTAGS: {tags}\n\n{(x['plaintext'] or '').strip()}\n")
es=[x for x in posts if not g.is_newsletter(x) and (x['plaintext'] or '').strip()]
ed=[x for x in posts if g.is_newsletter(x) and (x['plaintext'] or '').strip()]
def chunks(L,n):
    k=len(L)//n+1
    return [L[i:i+k] for i in range(0,len(L),k)]
for i,c in enumerate(chunks(es,6),1): dump(f'essays_{i}.txt',c); print('essays',i,len(c),sum(len(x['plaintext'].split()) for x in c),c[0]['published_at'][:10],c[-1]['published_at'][:10])
for i,c in enumerate(chunks(ed,4),1): dump(f'editions_{i}.txt',c); print('editions',i,len(c),sum(len(x['plaintext'].split()) for x in c),c[0]['published_at'][:10],c[-1]['published_at'][:10])

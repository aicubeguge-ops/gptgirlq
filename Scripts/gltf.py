"""Verify GLB buffers, packed textures, rig and shape keys without a DCC."""
import json,struct,sys,numpy as np,hashlib
from pathlib import Path
from expressions import keys
path=Path(sys.argv[1] if len(sys.argv)>1 else 'Models/GPT-Dragon-Girl.glb')
with path.open('rb') as b:
 magic,ver,total=struct.unpack('<4sII',b.read(12))
 assert magic==b'glTF' and ver==2 and total==path.stat().st_size
 n,t=struct.unpack('<II',b.read(8));assert t==0x4E4F534A
 g=json.loads(b.read(n));n,t=struct.unpack('<II',b.read(8));assert t==0x004E4942
 binary=b.read(n)
assert len(g['skins'])==1
jointset=[g['nodes'][j]['name'] for j in g['skins'][0]['joints']]
assert len(set(jointset))==68 and 'Mane.End' in jointset
assert all('Finger%dTip'%i+h in jointset for i in range(5) for h in ('.L','.R'))
assert len(g['images'])==3 and len(g['materials'])==8
def segment(idx):
 v=g['bufferViews'][idx];offset=v.get('byteOffset',0);length=v['byteLength']
 assert offset+length<=len(binary)
 return memoryview(binary)[offset:offset+length]
def read(a):
 d=g['accessors'][a]
 t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[d['componentType']]
 z={'VEC4':4,'VEC3':3,'VEC2':2,'SCALAR':1}[d['type']]
 def block(ref,kind,count,width):
  assert 'byteStride' not in g['bufferViews'][ref['bufferView']]
  return np.frombuffer(segment(ref['bufferView']),kind,count=count*width,offset=ref.get('byteOffset',0)).reshape(count,width)
 out=block(d,t,d['count'],z) if 'bufferView' in d else np.zeros((d['count'],z),dtype=t)
 if 'sparse' in d:
  s=d['sparse'];indices=s['indices'];kind={5125:'<u4',5123:'<u2',5121:'u1'}[indices['componentType']]
  ids=block(indices,kind,s['count'],1).ravel()
  assert np.all(ids[1:]>ids[:-1]) and ids.max()<len(out)
  out=out.copy();out[ids]=block(s['values'],t,s['count'],z)
 return out
for im in g['images']:
 data=segment(im['bufferView'])
 assert im['mimeType']=='image/png' and struct.unpack('>II',data[16:24])==(2048,2048)
assert not any('uri' in item for item in g['buffers']+g['images'])
verts=tris=0;names=[]
for m in g['meshes']:
 for p in m['primitives']:
  at=p['attributes'];indices=read(p['indices']);positions=read(at['POSITION']);uv=read(at['TEXCOORD_0'])
  assert p.get('mode',4)==4 and len(indices)%3==0 and indices.max()<len(positions)
  assert np.isfinite(positions).all() and np.isfinite(uv).all()
  q=read(at['WEIGHTS_0']);joints=read(at['JOINTS_0'])
  assert len(q)==len(positions)==len(joints) and joints.max()<68 and q.min()>=0 and np.allclose(q.sum(1),1)
  if 'targets' in p:
   names=m['extras']['targetNames'];assert names==keys and len(p['targets'])==16
   for tgt in p['targets']:
    d=read(tgt['POSITION'])
    assert np.isfinite(d).all() and np.max(abs(d))>0
  tris+=len(indices)//3;verts+=len(positions)
assert names and 50000<=tris<=120000
print(verts,tris,len(jointset),len(names),hashlib.sha256(path.read_bytes()).hexdigest())

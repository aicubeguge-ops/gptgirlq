import os,sys,hashlib,csv,zipfile,subprocess,tempfile
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def content():
 return sorted(p for p in Path('.').rglob('*') if p.is_file() and not any(k in p.parts for k in ['.git','__pycache__','node_modules','.venv']) and p.name not in ['SHA256SUMS.txt','Inventory.csv'] and not p.name.endswith(('.log','.tmp','.blend1','.pyc')))
desc={'QA':'验收记录','QA/Stage-Reviews':'阶段与复测图','Checkpoints':'可回退工程','Models':'交换模型及材质','Scripts':'构建、渲染或验证工具','Blender':'原生工程','Textures/4K':'高模 UV 图集','Textures/2K':'实时 UV 图集','Renders':'成品渲染与转台','Viewer':'离线网页源代码及依赖'}
files=content()
with open('QA/Inventory.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['path','bytes','purpose'])
 for p in files:w.writerow([p.as_posix(),p.stat().st_size,desc.get(p.parent.as_posix(),'项目说明或版本管理')])
files.append(Path('QA/Inventory.csv'))
Path('SHA256SUMS.txt').write_text(''.join(digest(p)+'  '+str(p)+'\n' for p in sorted(files)))
files.append(Path('SHA256SUMS.txt'))
out=Path(sys.argv[1] if len(sys.argv)>1 else '..').resolve();out.mkdir(exist_ok=True,parents=True)
z=out/'GPT-Dragon-Girl.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
 for p in sorted(files):archive.write(p,'GPT-Dragon-Girl/'+str(p))
z.with_suffix('.zip.sha256').write_text(digest(z)+'  '+z.name+'\n')
with tempfile.TemporaryDirectory(dir='..') as folder:
 with zipfile.ZipFile(z) as archive:archive.extractall(folder)
 fresh=Path(folder)/'GPT-Dragon-Girl'
 subprocess.run(['sha256sum','--check','--quiet','SHA256SUMS.txt'],cwd=fresh,check=True)
 for p in files:assert (fresh/p).stat().st_size==p.stat().st_size
 print(len(files),'ZIP files verified',z.stat().st_size,digest(z))

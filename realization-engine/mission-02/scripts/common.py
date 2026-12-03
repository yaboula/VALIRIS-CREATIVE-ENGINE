"""Shared, deterministic file operations for the repository distribution."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
from urllib.parse import unquote

MISSION = Path(__file__).resolve().parents[1]
ROOT = MISSION.parents[1]
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)|!\[[^\]\n]*\]\(([^)\n]+)\)')

def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def git_blob(path):
    path=Path(path)
    data=path.readlink().as_posix().encode() if path.is_symlink() else path.read_bytes()
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def write_json(path, value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def frontmatter(path):
    text=Path(path).read_text(encoding='utf-8')
    if not text.startswith('---\n') or '\n---\n' not in text[4:]:
        raise ValueError(f'No frontmatter: {path}')
    block,body=text[4:].split('\n---\n',1)
    # These authored entries intentionally use two scalar fields only.
    result={}
    for line in block.splitlines():
        if not line.strip():continue
        key,sep,value=line.partition(':')
        if not sep or key not in ('name','description'):raise ValueError(f'Invalid frontmatter field: {line}')
        value=value.strip()
        if value.startswith('"'):value=json.loads(value)
        elif value.startswith("'") and value.endswith("'"):value=value[1:-1].replace("''", "'")
        result[key]=value
    if set(result)!={'name','description'} or not all(result.values()):raise ValueError(f'Missing metadata: {path}')
    return result,body

def links(text):
    text=re.sub(r'```.*?```','',text,flags=re.S)
    for match in LINK.finditer(text):
        raw=match.group(1) or match.group(2)
        target=raw.strip().split(' "',1)[0].strip('<>')
        if re.match(r'[a-zA-Z][\w+.-]*:',target) or target.startswith('//'):continue
        file,_,anchor=target.partition('#')
        yield unquote(file),unquote(anchor),target

def anchors(text):
    found=set(re.findall(r'(?:id|name)=["\']([^"\']+)["\']',text))
    seen={}
    for line in text.splitlines():
        if not re.match(r'^#{1,6}\s',line):continue
        title=re.sub(r'^#+\s+','',line).strip().lower()
        slug=re.sub(r'[^\w\- ]','',title,flags=re.UNICODE).replace(' ','-')
        count=seen.get(slug,0);seen[slug]=count+1
        found.add(slug if not count else f'{slug}-{count}')
    return found

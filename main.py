from __future__ import annotations
import argparse,json,re
from pathlib import Path
from ai_client import complete
TOKEN=re.compile(r"\{[a-zA-Z_][a-zA-Z0-9_]*\}|\{\d+\}|%s|%d")
URL=re.compile(r"https?://\S+")
TAG=re.compile(r"</?[A-Za-z][^>]*>")
def protected(text): return {"tokens":sorted(TOKEN.findall(text)),"urls":sorted(URL.findall(text)),"tags":sorted(TAG.findall(text))}
def check_translation(source: str,translated: str,max_expansion=2.5) -> dict:
 a=protected(source); b=protected(translated); issues=[]
 for key in ("tokens","urls","tags"):
  missing=sorted(set(a[key])-set(b[key])); extra=sorted(set(b[key])-set(a[key]))
  if missing: issues.append({"type":"missing_"+key,"items":missing})
  if extra: issues.append({"type":"extra_"+key,"items":extra})
 if len(source)>0 and len(translated)/len(source)>max_expansion: issues.append({"type":"length_expansion","ratio":round(len(translated)/len(source),2)})
 return {"passed":not issues,"issues":issues,"source_characters":len(source),"translated_characters":len(translated)}
def translate(text,target):
 p=("Translate the text into "+target+". Preserve all placeholders, HTML tags, URLs and product names exactly. Return only the translated text.\n\nTEXT:\n"+text)
 return complete(p,"You are a professional localization specialist. Preserve formatting and variables exactly.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); c=s.add_parser("check"); c.add_argument("file"); t=s.add_parser("translate"); t.add_argument("file"); t.add_argument("--target",required=True); t.add_argument("--ai",action="store_true"); a=p.parse_args(); data=json.loads(Path(a.file).read_text())
 if a.cmd=="check": print(json.dumps(check_translation(data["source"],data["translated"]),indent=2))
 else:
  if not a.ai: p.error("Use --ai to generate a translation draft")
  print(translate(data["source"],a.target))
if __name__=="__main__":main()

"""Find citation candidates, then retrieve an authoritative entry by ID."""
import argparse
import collections
import math
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'references'
VOLUMES = ('初级上', '初级下', '中级上', '中级下')
ENTRY = re.compile(r'^【([EI][12]-P\d{3}-B\d+)】 (.+)\n(出处｜[^\n]+)\n', re.M)
OBLIGATION_ENDING = re.compile(r'(?:なきゃ|なくちゃ)(?:いけない|いけません|ならない|なりません)?(?:よ|ね)?$')

def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFKC',text).casefold() if c.isalnum())

def records(root=ROOT):
    files = [root / (volume + '.txt') for volume in VOLUMES]
    missing = [file.name for file in files if not file.is_file()]
    if missing:
        raise ValueError('四册索引不完整，缺少 ' + '、'.join(missing))
    for file in files:
        data = file.read_text(encoding='utf8')
        items = list(ENTRY.finditer(data))
        if not items or any(not item[3].startswith(f'出处｜{file.stem}册｜') for item in items):
            raise ValueError(f'索引文件为空、格式错误或册别不符：{file.name}')
        for i, match in enumerate(items):
            end = items[i+1].start() if i+1 < len(items) else len(data)
            key, title, cite = match.groups()
            yield key, title, cite, data[match.end():end].strip()

def features(term):
    return {term} | {term[i:i+n] for n in (2,3,4) for i in range(len(term)-n+1)}

def search(query, docs):
    terms = [term for word in query.split() if (term := normalize(word))]
    if not terms:
        return []
    # A sentence-final contraction commonly expresses obligation. Keep the
    # original query too, and leave conditional clauses to contextual lookup.
    if OBLIGATION_ENDING.search(normalize(query)):
        terms.append('なければなりません')
    # For a single katakana word, fragments shared by unrelated words
    # (e.g. デシリットル and リットル) do not establish a useful match.
    if len(terms) == 1 and re.fullmatch(r'[ァ-ヺー]+', terms[0]):
        grams = set(terms)
    else:
        grams = set().union(*(features(term) for term in terms))
    frequency = collections.Counter()
    candidates = []
    for doc in docs:
        title, body = normalize(doc[1]), normalize(doc[3])
        matches = [(g, g in title, g in body) for g in grams if g in title or g in body]
        frequency.update(g for g,_,_ in matches)
        candidates.append((doc,title,body,matches))
    scores = []
    for doc,title,body,matches in candidates:
        if matches:
            score = sum((1 + math.log((1+len(docs))/(1+frequency[g]))) * min(len(g),8) *
                        (4 if in_title else 1) for g,in_title,_ in matches)
            for term in terms:
                if term in title:
                    score += 35
                elif term in body:
                    score += 9
            scores.append((score,doc))
    return [doc for _,doc in sorted(scores,key=lambda x:(-x[0],x[1][0]))]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('query',nargs='?')
    group.add_argument('--id')
    parser.add_argument('--limit',type=int,default=6)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit must be positive')
    try:
        docs = list(records())
    except (OSError, ValueError) as error:
        parser.exit(2, f'无法检索教材：{error}\n')
    if args.id:
        for key,title,cite,body in docs:
            if key == args.id.upper():
                print(f'【{key}】 {title}\n{cite}\n{body}')
                return
        sys.exit('未找到该条目 ID。')
    hits = search(args.query,docs)
    if not hits:
        print('没有匹配候选。')
    for key,title,cite,_ in hits[:args.limit]:
        print(f'【{key}】 {title}\n{cite}')

if __name__ == '__main__':
    main()

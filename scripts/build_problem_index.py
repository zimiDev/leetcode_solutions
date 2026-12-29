"""Generate a unique problem index from the LeetHub topic block, preserving topic tags."""
import re
from pathlib import Path

START="<!---LeetCode Topics Start-->"
END="<!---LeetCode Topics End-->"
ROW=re.compile(r"^\|\s*\[([^\]]+)\]\((https://github\.com/zimiDev/leetcode_solutions/tree/main/([a-zA-Z0-9_-]+)/)\)\s*\|\s*(Easy|Medium|Hard)\s*\|\s*$")

def parse(text):
    if text.count(START)!=1 or text.count(END)!=1 or text.index(START)>text.index(END):
        raise ValueError("Missing or ambiguous LeetHub block")
    body=text.split(START,1)[1].split(END,1)[0]
    topic=None;problems={}
    for line in body.splitlines():
        if line.startswith("## "):topic=line[3:].strip()
        if not line.startswith("| ["):continue
        match=ROW.fullmatch(line)
        if not match or not topic:raise ValueError("Unexpected LeetHub row: "+line)
        name,url,slug,difficulty=match.groups()
        entry=problems.setdefault(slug,{"name":name,"url":url,"difficulty":difficulty,"topics":set()})
        if entry["difficulty"]!=difficulty:raise ValueError("Conflicting difficulty for "+slug)
        entry["topics"].add(topic)
    if not problems:raise ValueError("No problems found")
    return problems

def render(problems):
    order={"Easy":0,"Medium":1,"Hard":2}
    counts={k:sum(x["difficulty"]==k for x in problems.values()) for k in order}
    lines=["# Unique problem index","",
           "**"+str(len(problems))+" unique problems indexed** · "+" · ".join(f"{k}: {v}" for k,v in counts.items()),"",
           "Generated from the repository's LeetHub topic block. This is the synced repository index, not the total solved on LeetCode.","",
           "[Live profile](https://leetcode.com/u/zimidev/) · [Repository](../README.md)","",
           "| Problem | Difficulty | Topics |","| --- | --- | --- |"]
    for slug,x in sorted(problems.items(),key=lambda item:(order[item[1]["difficulty"]],int(item[0].split("-")[0]))):
        tags=", ".join(sorted(x["topics"]))
        lines.append(f'| [{x["name"]}]({x["url"]}) | {x["difficulty"]} | {tags} |')
    return "\n".join(lines)+"\n"

def main():
    root=Path(__file__).resolve().parents[1]
    output=root/"docs/problem-index.md";output.parent.mkdir(exist_ok=True)
    output.write_text(render(parse((root/"README.md").read_text())),encoding="utf-8")
    print("Generated",output)
if __name__=="__main__":main()

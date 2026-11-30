#!/usr/bin/env python3
import json, urllib.parse, sys
sys.path.insert(0, "pc_watch")
import watch

queries=["Lenovo ThinkCentre m920q", "m920q", "ThinkCentre 第8世代Core i7", "Lenovo Tiny Core i7"]
for keyword in queries:
    url=watch.ROOT+"/search/"+urllib.parse.quote(keyword)
    try:
        state=watch.next_json(watch.retrieve(url))["props"]["initialState"]
        s=state.get("searchState",{}).get("search",{})
        rr=s.get("result",{}); rows=rr.get("items",[])
        print("QUERY",keyword,"COUNT",len(rows),"RESULT_KEYS",list(rr.keys()),flush=True)
        for row in rows[:70]:
            title=row.get("title","")
            if any(x in title.lower() for x in ("m920", "thinkcentre", "tiny","i7-8700")):
                print("HIT",json.dumps({k:row.get(k) for k in ("id","title","price","openTime","status","url")},ensure_ascii=False),flush=True)
    except Exception as e:
        print("ERROR",keyword,type(e).__name__,str(e)[:200],flush=True)

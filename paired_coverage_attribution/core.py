
def run(data):
    sides=[]
    for label in ("before","after"):
        rows=data[label]
        if not isinstance(rows,list) or len(rows)>20000:
            raise ValueError("rows")
        mapped={}
        for row in rows:
            key,covered=row["id"],row["covered"]
            if not isinstance(key,str) or not key or key in mapped or type(covered) is not bool:
                raise ValueError("sample")
            mapped[key]=covered
        sides.append(mapped)
    before,after=sides
    common=before.keys()&after.keys()
    incoming=after.keys()-before.keys()
    outgoing=before.keys()-after.keys()
    return dict(common=len(common), gained=sum(after[k] and not before[k] for k in common),
                lost=sum(before[k] and not after[k] for k in common),
                incoming=len(incoming),incoming_covered=sum(after[k] for k in incoming),
                outgoing=len(outgoing),outgoing_covered=sum(before[k] for k in outgoing))

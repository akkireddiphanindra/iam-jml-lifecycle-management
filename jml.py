# Sample JML lifecycle demo - sample data only
ROLES={"SOC Analyst":["Sentinel-Read","Defender-Read"],"IAM Engineer":["Saviynt-Admin","Entra-Read"]}
SOD=[("Saviynt-Admin","Sentinel-Read")]
users={}
def grant(u,ent):
    for a,b in SOD:
        if ent in (a,b) and (a in users[u]["access"] or b in users[u]["access"]):
            print(f"SoD BLOCK: {u} cannot get {ent}"); return
    users[u]["access"].add(ent); print(f"Granted {ent} to {u}")
def joiner(u,role):
    users[u]={"role":role,"access":set(),"active":True}
    for e in ROLES[role]: grant(u,e)
def mover(u,new_role):
    users[u]["access"].clear(); users[u]["role"]=new_role
    for e in ROLES[new_role]: grant(u,e)
    print(f"{u} moved to {new_role}")
def leaver(u):
    users[u]["access"].clear(); users[u]["active"]=False; print(f"{u} disabled, all access revoked")
if __name__=="__main__":
    joiner("demo.user1","SOC Analyst"); mover("demo.user1","IAM Engineer"); leaver("demo.user1"); print(users)

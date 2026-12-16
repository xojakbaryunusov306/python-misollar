ovozlar=["Ali", "Vali", "Ali", "Aziza", "Ali"]
ovozlar_soni={}
for ism in ovozlar:
    if ism in ovozlar_soni:
        ovozlar_soni[ism]+=1
    else:
        ovozlar_soni[ism]=1
print(ovozlar_soni)
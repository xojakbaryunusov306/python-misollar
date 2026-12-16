savat={"choy": 2,"somsa": 3}
menyu={"choy": 5000,"somsa": 8000}
jami=0
for taom,soni in savat.items():
    jami=jami+menyu[taom]*soni
    print(jami)
vip_queue=[]
regular_queue=[]
people=[
    ("alex","vip"),
    ("bob","regular"),
    ("sarah","regular"),
    ("maria","vip"),
    ("mike","vip")
]
for name , status in people:
    if status == "vip":
        vip_queue.append(name)
    else:
        regular_queue.append(name)

final_result=vip_queue+regular_queue
print("service oreder:")
for person in final_result:
    print("*",person)
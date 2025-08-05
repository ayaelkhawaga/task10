treasure={
    "clues":["beach" , "cave" , "waterfall"],
    "locations": {
        "beach":{
            "items":["compass","shovel"],
            "hint":"dig here"
        },
        "cave":{
            "items":["lantern","gold coin"],
            "hint":"look behind rocks"
        }
    },
    "crew":["first mate","navigator"]
 }
treasure["crew"].append("cook")     #adding into dicctonary
treasure["locations"]["volcano"]= {         #adding volcano into locations
    "items":["diamond","lava boots"],
    "hint":"wear protection"  
}
treasure["clues"].append("volcano")               #adding volcano into clues
treasure["crew"].remove("navigator")       #removing navigator from crew

for location_name, data in treasure["locations"].items():
    if "gold coin" in data["items"]:
        print(f" treasure is found!! in {location_name} ")
for location_name, data in treasure["locations"].items():
    items_list = " , ".join(data["items"])
    print(f"{location_name} : {items_list}")

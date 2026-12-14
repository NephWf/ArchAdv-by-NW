import json,os
R='src/main/resources'
G=[("trail_ruins","Trail Ruins","Тропные руины","minecraft:suspicious_gravel",
 ["music_disc_relic","wayfinder_armor_trim_smithing_template","shaper_armor_trim_smithing_template","raiser_armor_trim_smithing_template","host_armor_trim_smithing_template"]+[s+"_pottery_sherd" for s in "howl friend sheaf danger burn heart heartbreak".split()]),
("cold_ocean_ruins","Cold Ocean Ruins","Холодные подводные руины","minecraft:suspicious_gravel",[s+"_pottery_sherd" for s in "plenty mourner explorer blade".split()]),
("warm_ocean_ruins","Warm Ocean Ruins","Тёплые подводные руины","minecraft:suspicious_sand",[s+"_pottery_sherd" for s in "angler shelter snort".split()]+["sniffer_egg"]),
("desert_pyramid","Desert Temple","Пустынный храм","minecraft:suspicious_sand",[s+"_pottery_sherd" for s in "skull prize miner archer".split()]),
("desert_well","Desert Well","Пустынный колодец","minecraft:suspicious_sand",[s+"_pottery_sherd" for s in "brewer arms_up".split()])]
EN={};RU={}
SH={"howl":"Вой","friend":"Друг","sheaf":"Сноп","danger":"Опасность","burn":"Ожог","heart":"Сердце","heartbreak":"Разбитое сердце","plenty":"Изобилие","mourner":"Скорбящий","explorer":"Исследователь","blade":"Клинок","angler":"Рыбак","shelter":"Укрытие","snort":"Фырканье","skull":"Череп","prize":"Награда","miner":"Шахтёр","archer":"Лучник","brewer":"Пивовар","arms_up":"Руки вверх"}
TR={"wayfinder":"Путник","shaper":"Скульптор","raiser":"Воспитатель","host":"Хозяин"}
def NAME_EN(i):
  if i.endswith("_pottery_sherd"): return i[:-14].replace("_"," ").title()+" Pottery Sherd"
  if i.endswith("_armor_trim_smithing_template"): return i.split("_")[0].title()+" Armor Trim"
  return {"music_disc_relic":"Music Disc (Relic)","sniffer_egg":"Sniffer Egg"}[i]
def NAME_RU(i):
  if i.endswith("_pottery_sherd"): return "Черепок «"+SH[i[:-14]]+"»"
  if i.endswith("_armor_trim_smithing_template"): return "Шаблон отделки «"+TR[i.split("_")[0]]+"»"
  return ru_item(i)
def ru_item(i):
  return {"music_disc_relic":"Пластинка «Relic»","sniffer_egg":"Яйцо нюхача"}.get(i)
def adv(path,parent,icon,key,crit,req,frame="task",bg=None):
  d={"icon":{"id":icon},"title":{"translate":f"advancements.archadv.{key}.title"},"description":{"translate":f"advancements.archadv.{key}.description"},"frame":frame,"show_toast":True,"announce_to_chat":frame!="task" or path!="root","hidden":False}
  if bg: d["background"]=bg; d["show_toast"]=False; d["announce_to_chat"]=False
  j={"display":d,"criteria":crit,"requirements":req}
  if parent: j["parent"]=parent
  p=f"{R}/data/archadv/advancement/{path}.json"; os.makedirs(os.path.dirname(p),exist_ok=True)
  json.dump(j,open(p,"w"),indent=2,ensure_ascii=False)
def inv(items): return {"trigger":"minecraft:inventory_changed","conditions":{"items":[{"items":items}]}}
adv("root",None,"minecraft:brush","root",{"brush":inv("minecraft:brush"),"sherd":inv("#minecraft:decorated_pot_sherds")},[["brush","sherd"]],bg="minecraft:block/suspicious_sand_0")
EN["root"]=("Archaeology","Get a brush or any pottery sherd. Track every rare archaeology find here");RU["root"]=("Археология","Получите кисть или любой черепок. Здесь отслеживаются все редкие археологические находки")
allc={}
for gid,en,ru,icon,items in G:
  crit={i:inv("minecraft:"+i) for i in items}
  adv(f"{gid}/root","archadv:root",icon,gid,crit,[items])
  EN[gid]=(en,f"Find any rare item while brushing in {en}");RU[gid]=(ru,f"Найдите любой редкий предмет, очищая кистью: {ru}")
  for i in items:
    allc[i]=inv("minecraft:"+i)
    adv(f"{gid}/{i}",f"archadv:{gid}/root","minecraft:"+i,i,{i:inv("minecraft:"+i)},[[i]])
    EN[i]=(NAME_EN(i),f"Obtain {NAME_EN(i)} from {en}");RU[i]=(NAME_RU(i),f"Добыто кистью: {NAME_RU(i)} ({ru})")
adv("collect_all","archadv:root","minecraft:decorated_pot","collect_all",allc,[[k] for k in allc],frame="challenge")
EN["collect_all"]=("Collect All","Obtain every rare archaeology item");RU["collect_all"]=("Собрать всё","Получите все редкие археологические предметы")
en={};ru={}
for k,v in EN.items():
  en[f"advancements.archadv.{k}.title"]=v[0];en[f"advancements.archadv.{k}.description"]=v[1]
  ru[f"advancements.archadv.{k}.title"]=RU[k][0];ru[f"advancements.archadv.{k}.description"]=RU[k][1]
json.dump(allc and list(allc),open("/tmp/items.json","w"))

os.makedirs(R+"/assets/archadv/lang",exist_ok=True)
json.dump(en,open(R+"/assets/archadv/lang/en_us.json","w"),indent=2,ensure_ascii=False)
json.dump(ru,open(R+"/assets/archadv/lang/ru_ru.json","w"),indent=2,ensure_ascii=False)

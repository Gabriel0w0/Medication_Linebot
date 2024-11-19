import json,os
 
def write(dictionary,filename):
    meal_list = []
    is_repeated = False
    if not os.path.isfile(filename):
        with open(filename, "w",encoding='utf-8') as json_file:
            json.dump(dictionary,json_file,indent=2,ensure_ascii=False)
    else:
        with open(filename,'r',encoding='utf-8') as json_file:
            f =  json_file.read()
            data = json.loads(f)
        if(type(data)==type(meal_list)):
            for i in data:
                if(i['id']==dictionary['id'] and i['type']==dictionary['type']):
                    is_repeated = True
                    print("時間段重複了")
                else:
                    meal_list.append(i)
        else:
            meal_list.append(data)
        meal_list.append(dictionary)
        with open(filename, "w",encoding='utf-8') as json_file:
            json.dump(meal_list,json_file,indent=2,ensure_ascii=False)
    if(is_repeated==True):return True
    else :return False
# Data to be written
#dictionary = {
#"id": "Testing",
#"type": "午餐",
#"time": "09:00",
#}
#if(__name__=="__main__"):
#    write(dictionary,"function\\mealtime_records.json")
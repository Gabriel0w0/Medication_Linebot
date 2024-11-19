import json,os
 
def check(id,mealtype,filename):
    list = []
    if not os.path.isfile(filename):
        return 'NONE'
    else:
        with open(filename,'r',encoding='utf-8') as json_file:
            f =  json_file.read()
        data = json.loads(f)
        if(type(data)==type(list)):
            for i in data:
                if(i['type']==str(mealtype) and i['id']==str(id)):
                    return i['time']
            return 'NONE'
        else:
            print(data)
            return 'NONE'
#if(__name__=="__main__"):
#    print(check("","breakfast","function\\mealtime_records.json"))
import json,os
 
def write(dictionary,filename):
    drug_list = []
    is_repeated = False
    if not os.path.isfile(filename):
        with open(filename, "w",encoding='utf-8') as json_file:
            dictionary['no.'] = 1
            json.dump(dictionary,json_file,indent=2,ensure_ascii=False)
    else:
        with open(filename,'r',encoding='utf-8') as json_file:
            f =  json_file.read()
            data = json.loads(f)
        times = 0
        if(type(data)==type(drug_list)):
            for i in data:
                if(i['id']==dictionary['id']):times += 1
                if(times==9):
                    print("超過9筆")
                    return True
                if(i['time']==dictionary['time'] and i['id']==dictionary['id'] and i['drug_name']==dictionary['drug_name']):
                    is_repeated = True
                    print("用藥資訊重複")
                else:
                    i['no.'] = times
                    drug_list.append(i)
        else:
            drug_list.append(data)
        dictionary['no.'] = times+1
        drug_list.append(dictionary)
        with open(filename, "w",encoding='utf-8') as json_file:
            json.dump(drug_list,json_file,indent=2,ensure_ascii=False)
    if(is_repeated==True):return True
    else :return False

def delete(user_id,no,filename):
    no = int(no)
    drug_list = []
    if not os.path.isfile(filename):
        print("記錄檔不存在!")
        return True #沒有資訊
    else:
        with open(filename,'r',encoding='utf-8') as json_file:
            f =  json_file.read()
            data = json.loads(f)
        if(type(data)==type(drug_list)):
            for i in data:
                if(i['id']==user_id and i['no.']==no):
                    print("略過!")
                    continue
                else:
                    drug_list.append(i)
        else:
            drug_list.append(data)
        with open(filename, "w",encoding='utf-8') as json_file:
            json.dump(drug_list,json_file,indent=2,ensure_ascii=False)    
# Data to be written
#dictionary = {
#    "time": "99:99",
#    "id": "測試用!",
#    "drug_name": "__"
#}
#if(__name__=="__main__"):
#    write(dictionary,"function\\medication_records.json")